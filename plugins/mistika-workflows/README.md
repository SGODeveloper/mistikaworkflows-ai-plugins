# Workflows AI plugin

**Let your AI assistant handle your media tasks.** Transcodes and proxies, color pipelines, metadata reports, VFX pulls, transcription, quality checks, deliveries and watch folders: describe what you need, and Claude or ChatGPT builds and runs it on your own computer with [Workflows AI](https://www.sgo.es/workflows-ai/?utm_source=claude&utm_medium=plugin&utm_campaign=workflows_ai_plugin&utm_content=readme_intro), which puts Mistika Workflows, SGO's media automation software, to work for your assistant.

## What you can ask for

- "Transcode every .mov in D:/rushes to ProRes 422 HQ and put the results in D:/masters."
- "Make H.264 proxies of today's footage, upload them to Frame.io and email me when they are done."
- "Watch this folder and convert everything that lands in it to DNxHR LB for the editors."
- "Apply the CDLs from this EDL and render EXR plates in ACES for the VFX team."
- "Copy only the clips used in this EDL to the backup drive and create MD5 checksums."
- "Make an SDR version of this Dolby Vision HDR master."
- "Run an automated QC on these masters, send them to our Aspera server and post a message in Slack."
- "Transcribe these interviews with Amberscript."
- "Export the frame rate and resolution of these clips to a CSV file."
- "Build a workflow for this delivery and save it as a template, so I can reuse it."

The assistant picks the right nodes, connects them, checks that the workflow is valid, runs it and tells you what it produced. When a value is missing, such as a destination or a login, it asks you instead of guessing.

## Why Mistika Workflows

- **Production-quality processing.** ProRes on Windows, macOS and Linux, DNxHD and DNxHR, XAVC, XDCAM, GPU-accelerated H.264 and H.265, OpenEXR and DPX, from camera RAW too (ARRI, RED, Sony, Canon, Blackmagic RAW, ProRes RAW), with color management and metadata preserved.
- **Your media is processed on your computer.** The files are processed locally by Mistika Workflows; the assistant works with the workflow, the file names and the results. Only the steps that use an online service of another company, such as transcription, cloud storage, transfers or review platforms, send your media to that service, and the assistant asks you first unless you named the service.
- **Nothing hidden.** Every run goes through the task queue, with its log, and the workflows the assistant builds can be saved and reused. With a Workflows Creator license you can also open them in Mistika Workflows to watch them and adjust them by hand.
- **More than transcoding.** More than 200 nodes:
  - **Color**: ACES (2.0 included), CDLs, 3D LUTs, CLF and Dolby Vision tone mapping.
  - **Editorial and VFX**: EDL-driven conforms and VFX pulls, reference movies, OpenTimelineIO timelines and ShotGrid publishing.
  - **Deliveries**: Aspera, Signiant, MASV, Filemail, FTP and SFTP, AWS S3, Azure, Google Drive, OneDrive, Dropbox, Frame.io, PIX, MediaSilo, YouTube and Vimeo, plus AS-11 masters and CableLabs ADI packages.
  - **Notifications**: email, Slack, Microsoft Teams, Discord and WhatsApp.
  - **Quality and transcription**: automated QC with Pulsar and QScan, loudness checks and Amberscript transcription.
  - **Metadata and files**: reports to CSV and ALE, renaming with metadata tokens, sorting, checksums and MHL, burn-ins and slates.
  - **Integrations**: DaVinci Resolve, After Effects, Mistika Boutique, Ultima and VR, EditReady and the ARRI Reference Tool, plus your own Python nodes and command-line tools.
- **Hands-off automation.** While Mistika Workflows is running, watch folders start a workflow as soon as files arrive, with notifications when it finishes or fails.
- **Your templates, your way.** The assistant can start from the templates you already use, or save the workflows it builds as new templates that your team can also launch from the Workflows Runner.

Services and applications from other companies, such as Amberscript, QC tools, cloud storage, After Effects or DaVinci Resolve, need your own account or installation.

## Get started

1. Install this plugin.
2. Ask your assistant: "Set up Workflows AI." If you do not have Mistika Workflows yet, the assistant helps you install it and get a Workflows AI license on the [Workflows AI page](https://www.sgo.es/workflows-ai/?utm_source=claude&utm_medium=plugin&utm_campaign=workflows_ai_plugin&utm_content=readme_get_started): the 30-day trial is free and needs no credit card. A Workflows Creator license works too.
3. Restart the app and ask for your first task.

Mistika Workflows does not need to be open: if it is closed, the assistant starts it, with its window or in the background.

Requirements: Mistika Workflows 11.7 or later, with a Workflows AI or Workflows Creator license. The Mistika Workflows tools work in the apps that run on your computer and connect to local MCP servers:

- Claude Desktop (chat and Cowork) on Windows and macOS, and Claude Code on Windows, macOS and Linux.
- Codex: tasks in the ChatGPT desktop app, the Codex CLI and the IDE extension.

They are not available in ChatGPT conversations (Chat and Work, also in the desktop app), on the web or on mobile: those run in the cloud, and Mistika Workflows runs on your computer.

## How it works

Mistika Workflows 11.7 and later include an MCP server, `workflowsMcpServer`. The Mistika Workflows installer installs it and connects it to the AI apps it finds on the computer, such as Claude Desktop and the ChatGPT desktop app. This plugin adds two skills:

- **`media-tasks`**: when you ask for a media task, such as a transcode, proxies, a metadata report, a color pipeline, a VFX pull, transcription, a quality check, a delivery or a watch folder, the assistant does it with Mistika Workflows. If Mistika Workflows is not connected yet, the assistant tells you what it takes and sets it up with you. It also answers what Mistika Workflows can do.
- **`get-started`**: takes you from no Mistika Workflows to a working setup, step by step. The assistant checks whether it is installed and connected, helps you get a license (the trial is free) and the installer for your operating system, connects an existing installation to your app, and troubleshoots a connection that fails.

## What this plugin runs, sends and fetches

The plugin contains instructions only (two skills). It runs no code when it is installed and it sends no data anywhere.

When you ask the assistant to install or connect Mistika Workflows, it may, with your confirmation and only where it can run commands on your computer (such as Claude Code or Codex):

- download the latest Mistika Workflows installer for your system from SGO's download server (`cdn1.www.sgo.es`), check its signature (on Linux, its published checksum) and open it, so you complete the installation yourself;
- read the SGO installation file (`installation.xml`) to find where Mistika Workflows is installed and which version it is;
- run `workflowsMcpServer --register-client` or `claude mcp add` to connect the installed MCP server to your app.

Everywhere else the assistant gives you the links and the steps instead.

## Privacy

This plugin collects no data: see the [privacy policy of the SGO plugins](https://github.com/SGODeveloper/mistikaworkflows-ai-plugins/blob/main/PRIVACY.md). Mistika Workflows and the sgo.es website are covered by the [SGO privacy policy](https://www.sgo.es/privacy-policy-statement/).

## Support

Visit [SGO support](https://support.sgo.es) or the [Workflows AI page](https://www.sgo.es/workflows-ai/?utm_source=claude&utm_medium=plugin&utm_campaign=workflows_ai_plugin&utm_content=readme_support).

## License

This plugin is released under the [Apache License 2.0](LICENSE); see also [NOTICE](NOTICE). The license covers the contents of this plugin only. It does not cover Mistika Workflows, which has its own license agreement, or the SGO and Mistika names and logos.
