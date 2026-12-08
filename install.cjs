#!/usr/bin/env node
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

function exists(target) {
  return fs.lstatSync(target, { throwIfNoEntry: false }) !== undefined;
}

function licenseDirectory(name) {
  if (name.startsWith('roblox-')) return 'roblox-skills';
  if (name.startsWith('blender-')) return 'blender-skills';
  if (name === 'game-designer') return 'agent-skills';
  return 'awesome-gamedev-agent-skills';
}

function install() {
  const source = path.join(__dirname, 'skills');
  const home = process.env.CODEX_HOME || path.join(os.homedir(), '.codex');
  const destination = path.resolve(home, 'skills');
  const skills = fs.readdirSync(source, { withFileTypes: true })
    .filter(entry => entry.isDirectory()).map(entry => entry.name).sort();
  fs.mkdirSync(destination, { recursive: true });
  const staging = fs.mkdtempSync(path.join(destination, '.roblox-rpg-install-'));
  let installed = 0;
  const skipped = [];
  try {
    for (const name of skills) {
      const target = path.join(destination, name);
      if (exists(target)) {
        skipped.push(name);
        continue;
      }
      const staged = path.join(staging, name);
      fs.cpSync(path.join(source, name), staged, { recursive: true });
      // Skills with an upstream LICENSE also carry any applicable notices in their own folder.
      if (!exists(path.join(staged, 'LICENSE'))) {
        const notices = path.join(__dirname, 'licenses', licenseDirectory(name));
        for (const file of fs.readdirSync(notices)) {
          fs.copyFileSync(path.join(notices, file), path.join(staged, file), fs.constants.COPYFILE_EXCL);
        }
      }
      try {
        fs.renameSync(staged, target);
      } catch (error) {
        // Another installer may have completed this skill while we staged it.
        if (!exists(target)) throw error;
        skipped.push(name);
        continue;
      }
      installed++;
    }
  } finally {
    fs.rmSync(staging, { recursive: true, force: true });
  }
  console.log(`Installed ${installed} of ${skills.length} skills in ${destination}.`);
  if (skipped.length) console.log(`Skipped ${skipped.length} existing paths: ${skipped.join(', ')}.`);
  if (installed) console.log('Open a new Codex session to use the skills.');
}

try {
  install();
} catch (error) {
  console.error(`Installation failed: ${error.message}`);
  process.exitCode = 1;
}
