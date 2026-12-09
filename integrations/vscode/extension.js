const vscode = require('vscode');

function activate(context) {
  const endpoint = vscode.Uri.parse('https://staticbox.co/mcp');
  const trial = vscode.Uri.parse('https://staticbox.co/start?ref=vscode_extension');

  context.subscriptions.push(
    vscode.lm.registerMcpServerDefinitionProvider('staticbox.browser', {
      provideMcpServerDefinitions() {
        return [new vscode.McpHttpServerDefinition('StaticBox', endpoint)];
      },
    }),
    vscode.commands.registerCommand('staticbox.startTrial', () => vscode.env.openExternal(trial)),
  );
}

module.exports = { activate };
