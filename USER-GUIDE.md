# Media Editor User Guide

> Ask Claude to edit a photo, a clip or a sound file and it does the work on your own computer. This guide covers the steps you take yourself: setup, everyday requests, checks and updates.

---

## 1. OVERVIEW

You will see four names for the Media Editor tools. They are one program and three ways to install it, and you install only one of them. Type each command on one line in a terminal, from the repository folder.

| Name | What it is | Do you install it? |
| --- | --- | --- |
| Media Editor runtime | The program that edits images, video and audio. It carries its own ffmpeg | Never on its own. It comes inside the three below |
| Desktop extension | One `.mcpb` file for Claude Desktop | **Yes, for the Media Editor Project** |
| Claude Code plugin | A folder for Claude Code, the terminal app. It ships the `media-editor` command that runs the tools. Its check is `media-editor health` | Only if you work in Claude Code |
| Standalone `media-editor` command | The same command, linked onto your path once, for Codex, OpenCode, Pi or any other terminal agent. Its check is `media-editor health` | Only if you work in a terminal agent other than Claude Code |

claude.ai and Cowork do not install a plugin that has a `bin/` folder, so a claude.ai user takes the extension route in Claude Desktop.

Pick by where you chat with Claude:

| Where you chat | What to install | What the Media Editor Project can do |
| --- | --- | --- |
| Claude Desktop on macOS, Windows or Linux | The Desktop extension | Edit your files and save the results |
| Claude Code in a terminal | The Claude Code plugin, see `INSTALL-GUIDE.md` | Edit your files and save the results |
| Codex, OpenCode, Pi or another terminal agent | The standalone `media-editor` command, see `INSTALL-GUIDE.md` | Edit your files and save the results |
| claude.ai in a browser, or the mobile app | Nothing, the tools cannot run there | Advise only: it gives you the exact command to run yourself |

The tools run on your own computer, so only Claude Desktop and terminal agents such as Claude Code, Codex, OpenCode or Pi can reach them. Your files never leave your machine.

---

## 2. SET UP

### Your files

Every setup uses the `media files` folder of this repository (`AI Systems/Media Editor/media files/`). Git keeps its three folders but not the files in them.

```text
media files/
├── import/   the files you want edited
├── export/   where every result lands, one file directly, several in a numbered folder
└── tests/    sample files for trying things out
```

No ffmpeg or Node.js needed for the extension. It brings its own.

### In Claude Desktop

You need Claude Desktop, signed in with the account that has the Media Editor Project. It runs on macOS 11+, Windows 10+ and, in beta, Ubuntu 22.04+ or Debian 12+.

1. Get the extension file for your computer, 65 to 74 MB. Download it from the [latest release](https://github.com/MichelKerkmeester/media-editor_image-video-audio-ffmpeg/releases/latest), or build it with section 3 of `INSTALL-GUIDE.md`.

   | Your computer | File |
   | --- | --- |
   | Mac with an Apple chip (M1 or later) | `media-editor-darwin-arm64.mcpb` |
   | Mac with an Intel chip | `media-editor-darwin-x64.mcpb` |
   | Windows | `media-editor-win32-x64.mcpb` |
   | Linux on x64 | `media-editor-linux-x64.mcpb` |
   | Linux on arm64 | `media-editor-linux-arm64.mcpb` |

   Which Mac? Apple menu > About This Mac > Chip.

2. Open **Settings > Extensions > Advanced settings**, click **Install Extension…** under **Extension Developer** and choose your `.mcpb` file.
3. **Folders Media Editor may open:** `AI Systems/Media Editor/media files`. Remove any empty **Directory path** row, or the tools will not start.
4. **Output folder:** `AI Systems/Media Editor/media files/export`.
5. Click **Save** and restart Claude Desktop.
6. **No Project yet?** Create one named Media Editor on claude.ai, paste `claude project/Custom Instructions.md` into its instructions and upload every file in `claude project/knowledge/`. Keep the filenames unchanged and remove any older upload of the same document.
7. In Claude Desktop, open **Projects > Media Editor** and start a new chat.
8. Under **+ > Connectors**, switch Media Editor on.

### In Claude Code

You need Node.js 20.9.0 or later on your path. From the repository folder:

```bash
cd runtime
npm install
npm run bundle -- --target darwin-arm64
npm run plugin
```

Use your own key in place of `darwin-arm64`: `darwin-x64`, `win32-x64`, `linux-x64` or `linux-arm64`. Then start Claude Code in the folder that holds your media, with the plugin loaded:

```bash
claude --plugin-dir "<path to>/runtime/claude-plugin"
```

The plugin needs no settings. [The plugin README](./runtime/claude-plugin/README.md) has the details.

### In Codex, OpenCode, Pi or another terminal agent

1. Open the repository folder in your agent and point the model at `AGENTS.md`. It loads `sk-media-editor/SKILL.md` and works as the Media Editor from then on.
2. Link the command once, with Node.js 20.9.0 or later:

   ```bash
   cd runtime
   npm install
   npm run build
   npm link
   ```

3. `media-editor health` now works from any folder. `npm unlink -g media-editor-mcp` removes it.

Without the command, the agent runs ffmpeg and ffprobe from your path. `INSTALL-GUIDE.md` covers a manual ffmpeg install for macOS, Ubuntu and Windows.

### In claude.ai in a browser, or the mobile app

Create the Project as in step 6 of the Claude Desktop setup. No local tool can run there, so it advises only. It gives the exact ffmpeg command, where the result lands and how to check it, and says plainly that nothing ran.

---

## 3. THE EASIEST WAY: ASK CLAUDE

Open Claude in the media folder and say what you want in plain words, in English or Dutch. For example: `make hero.png smaller`, `cut the first 10 seconds of talk.mp4` or just `make it smaller`. Claude reads `AGENTS.md`, works out the rest and asks one question when it must.

- `Resize photo.jpg in media files/import to 800 pixels wide as WebP.` resizes one photo
- `Make CleanShot 2026-10-03 at 16.46.54.png a WebP for the website` converts a screenshot and proposes a name
- `compress this video for email` routes to Video
- `extract the audio from this video file` pulls the audio out of a video
- `turn this into adaptive streaming` builds a streaming ladder
- `the file is corrupted, please recover it` asks for a repair
- `save it as hero-800.webp` names the result yourself, and then Claude does not ask

A wish said in so many words wins over every other signal. A file name is the strongest hint. With two wishes the earliest one wins. When nothing matches, Claude asks one question in plain words and waits. The table of what you say and what you get is in the [README](./README.md#7--modes-and-routing).

Claude edits, converts, compresses and streams media that already exists. It does not generate a new image, video or clip from a prompt.

---

## 4. YOUR RESULTS

Before it writes, Claude looks at the content and proposes a plain name such as `team-offsite-hero.webp`. It waits for your yes, and the reply then names the new file in `media files/export`. A command to run instead of a saved file means the tools did not run, see section 7.

1. One result lands straight in `media files/export/` under its readable name.
2. An operation that writes several files, such as an HLS ladder or a batch resize, gets one numbered folder like `001 - product-shot-sizes/`. For a batch, Claude asks once before it writes.
3. A name that is already taken becomes `-2`, `-3` and so on, so an earlier result is never replaced.
4. Your media stays on your machine. `.gitignore` ignores everything in the three folders except their `.gitkeep` files.

---

## 5. CHECK THAT IT WORKS

1. Ask `Run media_health and tell me what it found.` It should report ffmpeg and ffprobe found and list your folder. Allow the tool if asked. In a terminal agent, run `media-editor health` instead.
2. Add a photo to `media files/import` and ask `Resize photo.jpg in media files/import to 800 pixels wide as WebP.`, using your file's name.
3. The reply first proposes a readable name for the result and waits. Say yes, and the reply names the new file in `media files/export`. A command to run instead of a saved file means the tools did not run, see section 7.
4. To prove the clone itself, run the router check from the repository folder. It needs Bash and Python 3, and calls no model and no network:

   ```bash
   bash benchmark/router/run_fixtures.sh
   ```

   It should print:

   ```text
   PASSED 115/115 fixtures
   PASSED 690/690 differential checks (115 inputs x 6 host states, 16 wish patterns, 6 modes in parity)
   ```

The router check covers routing only. Step 2 is the real test.

---

## 6. UPDATE

1. Pull the newest files, or download the matching file from the [latest release](https://github.com/MichelKerkmeester/media-editor_image-video-audio-ffmpeg/releases/latest).
2. Rebuild what you use. Run `npm run bundle` in `runtime` for the extension, `npm run plugin` for the Claude Code plugin, or `npm run build` for the standalone command. Then reinstall the extension and start a new chat.
3. Run the checks in section 5 again.
4. Read the newest file in `sk-media-editor/changelog/` to see what changed. The latest is `v1.1.1.0.md`.
5. If you use a Project, replace its custom instructions with the new `claude project/Custom Instructions.md` and re-upload every changed file in `claude project/knowledge/` under the same filename.

---

## 7. TROUBLESHOOTING

| What you see | Why | What to do |
| --- | --- | --- |
| Claude gives you an ffmpeg command instead of editing | The tools are off, or you are on claude.ai in a browser or the mobile app | Use Claude Desktop, and check **+ > Connectors** in the chat |
| "Unable to connect to extension server" in the extension settings | A **Directory path** row under **Folders Media Editor may open** is empty, so Claude Desktop treats the required setting as missing and never starts the tools | Remove every empty row with its **×** button, click **Save**, then switch the extension off and on |
| Media Editor is missing from **+ > Connectors** | Claude Desktop has not loaded the extension yet | Restart Claude Desktop. If it is still missing, check **Settings > Extensions** |
| `CONFIG_MISSING` | No folder is listed under **Folders Media Editor may open** | Add your media folders in the extension settings under **Settings > Extensions** |
| `PATH_NOT_ALLOWED` | The file sits outside the folders you listed | Add its folder to the extension settings, or move the file into a listed folder. In a terminal agent, start it in the folder that holds the file |
| `media_health` says ffmpeg is missing and names `media_setup_ffmpeg` | The ffmpeg that ships with the extension cannot run on this computer | Ask Claude to run `media_setup_ffmpeg`. It shows the download address, size and checksum first and downloads only after you agree |
| The install fails or the tools never start | The file does not match your computer | Check the table in section 2 and install the matching file |
| A result cannot be edited again | The output folder is not inside a listed folder | Set **Output folder** to `media files/export`, inside your listed `media files` folder |
| Claude says it cannot rename a file | The extension or plugin predates `media_rename` | Rebuild with `npm run bundle` or `npm run plugin`, reinstall and start a new chat |
| The request routed to the wrong mode | Another reading of your words scored higher | Say what you want more plainly, such as naming the file or the result. To see a route, run `python3 benchmark/router/route_contract.py "<request>"` |
| A long transcode looks stuck | Large sources take minutes. A tool stops at `PROCESS_TIMEOUT` after 1800 seconds by default | Split or trim the file, or raise `MEDIA_EDITOR_TIMEOUT_SECONDS` |
| `PROCESS_FAILED` | The input may be damaged | Ask Claude to run `media_probe` on it, and ask Claude to repair a damaged file |

---

## 8. RELATED RESOURCES

- [README.md](./README.md): what the Media Editor is, how it routes and its 40 tools
- [AGENTS.md](./AGENTS.md): the entry point, export protocol and routing registry your agent follows
- [INSTALL-GUIDE.md](./INSTALL-GUIDE.md): Building the extension, the Claude Code plugin, the standalone command for any terminal agent and a manual ffmpeg install
- [claude project/README.md](./claude%20project/README.md): What the Media Editor Project contains and how to update it
- [runtime/README.md](./runtime/README.md): The server behind the tools, its 40 tools and settings
- [runtime/claude-plugin/README.md](./runtime/claude-plugin/README.md): The Claude Code plugin
- [SYNC.md](./SYNC.md): how the Project package is kept in step with the skill
