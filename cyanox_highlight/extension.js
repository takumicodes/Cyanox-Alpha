const vscode = require('vscode');

function activate(context) {
  const runCommand = vscode.commands.registerCommand('cyanox.runFile', async () => {
    const editor = vscode.window.activeTextEditor;
    if (!editor) {
      vscode.window.showErrorMessage('Open a .cn file first.');
      return;
    }

    const document = editor.document;
    const filePath = document.uri.fsPath;
    if (!filePath.toLowerCase().endsWith('.cn')) {
      vscode.window.showErrorMessage('The run command works only for Cyanox (.cn) files.');
      return;
    }

    if (document.isDirty) {
      await document.save();
    }

    // Check if cyanox CLI is installed
    const cp = require('child_process');
    cp.exec('cyanox --version', (error) => {
      if (error) {
        vscode.window.showErrorMessage(
          'Cyanox CLI not found. Please install it with: pip install cyanox-lang'
        );
        return;
      }

      const terminal = vscode.window.activeTerminal || vscode.window.createTerminal('Cyanox Run');
      terminal.show(true);
      terminal.sendText(`cyanox "${filePath}"`);
    });
  });

  context.subscriptions.push(runCommand);
}

function deactivate() {}

module.exports = {
  activate,
  deactivate,
};
