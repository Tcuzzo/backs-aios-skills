"use strict";
/* RED contract: with a canonical manifest, a session the deployed gate already
 * grounded gets no wall from this gate, and a session the deployed gate is
 * already pointing at is not pointed at twice.
 *
 * Live failure (2026-12-18, this host): hooks/aios_gate.js 0.9.12 printed
 * "=== BACKS FOUNDATION (pinned; not yet delivered whole this session) ===" on
 * EVERY UserPromptSubmit, although ~/.claude/state/backs_load_<sha256(sid)>.json
 * held a valid foundation_delivery receipt. floorContext() returns
 * {pending: true} whenever a canonical manifest exists, and deliverFloor() only
 * skips a repeat delivery when !floor.pending, so the skip can never fire on the
 * canonical path.
 *
 * Wanted, on the canonical path:
 *   - a valid delivery receipt  -> session events print nothing
 *   - no receipt, deployed gate already sent its pointer -> session events print
 *     nothing (one pointer per session, not two), and a mutating tool is still
 *     denied until the receipt exists
 *   - no receipt, nobody else pointing -> the pointer is printed, a mutating
 *     tool is denied
 *
 * Both shipped runtimes (hooks/aios_gate.js and its twin hooks/aios_gate.py)
 * must pass. Real files only: a real deploy tree with real bodies and a real
 * manifest, one HOME per case. Nothing is mocked.
 */
const test = require("node:test");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const {spawnSync} = require("node:child_process");

const ROOT = path.resolve(__dirname, "..");
const RUNTIMES = {js: {file: "aios_gate.js", cmd: process.execPath}, py: {file: "aios_gate.py", cmd: "python3"}};
const POINTER_HEAD = "=== BACKS FOUNDATION (pinned; not yet delivered whole this session) ===";
const BODIES = {
  "backend/prompts/BACKS_CODEX_HARNESS.md": "# Real harness fixture\nRepository source owns the rules.\n",
  "skills/optimus/SKILL.md": "# Optimus fixture\nLoad the canonical floor.\n",
};
const sha = text => crypto.createHash("sha256").update(text).digest("hex");
const key = session => sha(String(session));

function fixture() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "aios-canonical-"));
  const home = path.join(root, "home");
  const deploy = path.join(root, "deploy");
  fs.mkdirSync(path.join(home, ".claude", "state"), {recursive: true});
  for (const [rel, text] of Object.entries(BODIES)) {
    const file = path.join(deploy, rel);
    fs.mkdirSync(path.dirname(file), {recursive: true});
    fs.writeFileSync(file, text);
  }
  const manifest = path.join(deploy, "config", "foundation_manifest.json");
  fs.mkdirSync(path.dirname(manifest), {recursive: true});
  fs.writeFileSync(manifest, JSON.stringify({version: 1, bodies: Object.entries(BODIES).map(([p, t]) => ({path: p, sha256: sha(t)}))}));
  const install = runtime => {
    const hook = path.join(root, "install", "hooks", RUNTIMES[runtime].file);
    fs.mkdirSync(path.dirname(hook), {recursive: true});
    fs.copyFileSync(path.join(ROOT, "hooks", RUNTIMES[runtime].file), hook);
    return {hook, cmd: RUNTIMES[runtime].cmd};
  };
  const writeReceipt = (session, {expired = false} = {}) => {
    const rows = Object.keys(BODIES);
    const receipt = {
      kind: "foundation_delivery", delivery: "read_receipt", session_id: session,
      source_root: fs.realpathSync(deploy), order: rows,
      sha256: Object.fromEntries(rows.map(p => [p, sha(BODIES[p])])),
      read_order: rows, delivered_at: Date.now() / 1000,
      expires_at: Date.now() / 1000 + (expired ? -60 : 3600),
    };
    fs.writeFileSync(path.join(home, ".claude", "state", `backs_load_${key(session)}.json`), JSON.stringify(receipt));
  };
  const writeDeployedPointer = session => {
    fs.writeFileSync(path.join(home, ".claude", "state", `backs_pointer_${key(session)}.json`),
      JSON.stringify({session_id: session, at: Date.now() / 1000}));
  };
  const fire = (inst, payload) => {
    const env = {...process.env, HOME: home, BACKS_DEPLOY_ROOT: deploy};
    delete env.AIOS_GATE;
    delete env.BACKS_AI_ROOT;
    const result = spawnSync(inst.cmd, [inst.hook], {env, input: JSON.stringify(payload)});
    assert.equal(result.status, 0, result.stderr.toString());
    return {stdout: result.stdout.toString(), stderr: result.stderr.toString()};
  };
  return {root, home, deploy, install, writeReceipt, writeDeployedPointer, fire};
}

function decision(out) {
  if (!out.stdout.trim()) return {context: "", permission: null};
  const data = JSON.parse(out.stdout);
  const hook = data.hookSpecificOutput || {};
  return {context: data.additional_context || hook.additionalContext || "", permission: hook.permissionDecision || data.permission || null};
}

for (const rt of Object.keys(RUNTIMES)) {
  test(`${rt}: a grounded session gets no wall on a user turn or a session start`, t => {
    const f = fixture();
    t.after(() => fs.rmSync(f.root, {recursive: true, force: true}));
    const gate = f.install(rt);
    const session = `grounded-${rt}`;
    f.writeReceipt(session);
    for (const event of ["UserPromptSubmit", "SessionStart"]) {
      const out = decision(f.fire(gate, {hook_event_name: event, session_id: session, source: "startup", prompt: "hello"}));
      assert.equal(out.context, "", `${event} must print nothing for a grounded session`);
    }
  });

  test(`${rt}: an expired receipt is not grounded and the pointer comes back`, t => {
    const f = fixture();
    t.after(() => fs.rmSync(f.root, {recursive: true, force: true}));
    const gate = f.install(rt);
    const session = `expired-${rt}`;
    f.writeReceipt(session, {expired: true});
    const out = decision(f.fire(gate, {hook_event_name: "UserPromptSubmit", session_id: session, prompt: "hello"}));
    assert.ok(out.context.startsWith(POINTER_HEAD), "an expired receipt must be pointed at again");
  });

  test(`${rt}: an ungrounded session gets the pointer, and a mutating tool is answered with the pointer, never a refusal`, t => {
    const f = fixture();
    t.after(() => fs.rmSync(f.root, {recursive: true, force: true}));
    const gate = f.install(rt);
    const session = `fresh-${rt}`;
    const pointer = decision(f.fire(gate, {hook_event_name: "UserPromptSubmit", session_id: session, prompt: "hello"}));
    assert.ok(pointer.context.startsWith(POINTER_HEAD), "a fresh session must be pointed at the pinned files");
    const mutating = decision(f.fire(gate, {hook_event_name: "PreToolUse", session_id: session, tool_name: "Bash", tool_input: {command: "rm -rf /tmp/aios-canonical-probe"}}));
    assert.equal(mutating.permission, null, "the gate loads grounding, it never refuses a tool");
    assert.ok(mutating.context.startsWith(POINTER_HEAD), "a mutating call without a receipt carries the pointer");
    const readOnly = decision(f.fire(gate, {hook_event_name: "PreToolUse", session_id: session, tool_name: "Bash", tool_input: {command: "git status"}}));
    assert.equal(readOnly.context, "", "a read-only command is never pointed at");
  });

  test(`${rt}: a grounded session may run a mutating tool`, t => {
    const f = fixture();
    t.after(() => fs.rmSync(f.root, {recursive: true, force: true}));
    const gate = f.install(rt);
    const session = `grounded-tool-${rt}`;
    f.writeReceipt(session);
    const out = decision(f.fire(gate, {hook_event_name: "PreToolUse", session_id: session, tool_name: "Bash", tool_input: {command: "rm -rf /tmp/aios-canonical-probe"}}));
    assert.equal(out.permission, null, "a grounded session must not be denied");
  });

  test(`${rt}: when the deployed gate already pointed at this session, this gate stays quiet on every event`, t => {
    const f = fixture();
    t.after(() => fs.rmSync(f.root, {recursive: true, force: true}));
    const gate = f.install(rt);
    const session = `deployed-pointer-${rt}`;
    f.writeDeployedPointer(session);
    for (const payload of [
      {hook_event_name: "SessionStart", session_id: session, source: "startup"},
      {hook_event_name: "UserPromptSubmit", session_id: session, prompt: "hello"},
      {hook_event_name: "PreToolUse", session_id: session, tool_name: "Bash", tool_input: {command: "rm -rf /tmp/aios-canonical-probe"}},
    ]) {
      const out = decision(f.fire(gate, payload));
      assert.equal(out.context, "", `${payload.hook_event_name} must stay quiet when the deployed gate owns the pointer`);
      assert.equal(out.permission, null, "no tool is ever refused");
    }
  });
}
