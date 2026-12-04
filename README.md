This is Pokeclicker for [Archipelago](https://archipelago.gg/). It is not a standalone game and must be connected to an AP server to make progress.

The web client is located at:
https://hallstead.github.io/AP-Pokeclicker/

The desktop client is located at:
https://github.com/Hallstead/Pokeclicker-desktop/releases/latest

To connect to the server:
- Enter your host address, port, and slot name (and password if you have one).
- Then click the "Connect (Archipelago)" button.

-----------------------------------------------

# From Official Pokeclicker:
> [!NOTE]
> PokéClicker is still in development!

# Developer instructions

## Guidelines
- Make sure the build script is a success. We won't test Pull Requests that fail the building script.
- We won't accept balance Pull Requests, unless it's from a developer or Code Contributor (Discord roles).
- Pull Requests adding new translatable content should link to a Pull Request in the [translation repo](https://github.com/pokeclicker/pokeclicker-translations) adding your new strings. See the Developer instructions on that repo for more info.
- Split Pull Requests into smaller Pull Requests when possible. It will make it easier for us to review, and easier for you if something's needs to be changed or is rejected.

**A note on AI tools:** AI-assisted contributions are welcome, but "vibe-coded" PRs are not. If you use AI to help write code, you must understand it, review it, and test it before opening a pull request, and be able to explain and defend your changes during review. PRs that appear to be unreviewed AI output may be closed.

## Editor/IDE setup

We have an [EditorConfig](https://editorconfig.org/) and linting configured, to help everyone write similar code. You will find our recommended plugins for VSCode below, however you should be able to find a plugin for other IDEs as well.

* [EditorConfig](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig)
* [ESLint](https://marketplace.visualstudio.com/items?itemName=dbaeumer.vscode-eslint)
* [Stylelint](https://marketplace.visualstudio.com/items?itemName=stylelint.vscode-stylelint)

## Building from Source

First make sure you have git and npm available as command-line utilities (so you should install Git and NodeJS if you don't have them already).

Open a command line interface in the directory that contains this README file, and use the following command to install PokéClicker's other dependencies locally:
```cmd
npm run clean
```

Then finally, run the following command in the command line interface to start a browser running PokéClicker.
```cmd
npm start
```

> [!TIP]
> Changes to the sourcecode will automatically cause the browser to refresh. <br/>
> This means you don't need to compile TypeScript yourself. Gulp will do this for you :thumbsup:


## Use Google cloud shell _(alternative)_
[![Google Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.png)](https://console.cloud.google.com/cloudshell/open?git_repo=https://github.com/pokeclicker/pokeclicker&git_branch=develop&page=editor&open_in_editor=README.md)
```cmd
npm clean-install
npm start
```
Click the [Web Preview](https://cloud.google.com/shell/docs/using-web-preview) Button and select port `3001` from the displayed menu.<br/>
Cloud Shell opens the preview URL on its proxy service in a new browser window.

## Deploying a new version to Github Pages
> [!IMPORTANT]
> Before deploying, check that the game compiles and starts up without errors.

Then run the following:
```cmd
npm run website
```
This will populate the `/docs` folder.

After this command completes you can now publish this to your GitHub pages branch using:
```cmd
npm run publish
```
Which by default will push to the `master` branch
