// Keep the renderer's data synchronized with the interactive site's definitions.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'html', 'app.js'), 'utf8').split('const $=')[0];
const context = {};
vm.createContext(context);
vm.runInContext(source + '\nthis.data = steps;', context);
fs.writeFileSync(path.join(root, 'assets', 'steps.json'), JSON.stringify(context.data, null, 2) + '\n');
console.log('Exported 22 transformation definitions to assets/steps.json.');
