"""The packages of the plugins for directories with their own listing rules.

The skills and the README of a plugin are written once, for every app, and
the Claude directory and the marketplace in this repository use them as they
are. The Claude directory does not list software that generates audio, video
or images with an AI model, so the plugin folder leaves those features of
Mistika Workflows out and tells the assistant not to use them
(scripts/checkManifests.py checks it). A directory whose rules differ gets a
variant of the package, built by scripts/buildPackages.py:

- openai: the OpenAI plugin directory (ChatGPT and Codex). Its guidelines do
  not allow advertising pricing, subscriptions, free trials, discounts or
  promotions, linking to checkout, plans or upgrade pages, or displaying
  subscription plans. Its package leaves out the free trial: for licenses
  it points to the Workflows AI page, the same page as the websiteURL of the
  listing. Its links carry the campaign of the plugin with ChatGPT as their
  source, where the plugin folder has Claude. Its review also flags descriptions
  that reference another AI assistant, so the skill descriptions and the
  introduction of the README name no other assistant. Its package offers
  every feature of Mistika Workflows, the AI dubbing, voice and enhancement
  services included.
"""

from __future__ import annotations

from typing import Tuple

from checkManifests import PORTABLE_MANIFEST, checkPortablePackage
from forbiddenText import CforbiddenText
from packageVariant import CpackageVariant
from textReplacement import CtextReplacement
from textSubstitution import CtextSubstitution

# Every link of the plugin to SGO's web goes to the Workflows AI page, where
# Google Tag Manager keeps the campaign of the visit (the sgo_attribution
# cookie) for the trial or the purchase that follows. The campaign is
# marketing's: the app the link is read in (utm_source) and the place of the
# plugin it is in (utm_content).
WORKFLOWS_AI_PAGE = "https://www.sgo.es/workflows-ai/"
CLAUDE_SOURCE = "claude"
OPEN_AI_SOURCE = "chatgpt"


def campaignUrl(source: str, content: str) -> str:
    """The Workflows AI page with the campaign of the plugin, for one app
    (source) and one place of the plugin (content)."""
    return f"{WORKFLOWS_AI_PAGE}?utm_source={source}&utm_medium=plugin&utm_campaign=workflows_ai_plugin&utm_content={content}"


def pageLink(source: str, content: str) -> str:
    """A Markdown link to the Workflows AI page, as campaignUrl."""
    return f"[Workflows AI page]({campaignUrl(source, content)})"


# Text that the OpenAI guidelines do not allow, or that points to the plans
# page; the build fails when any of it is left in the package.
OPEN_AI_FORBIDDEN_TEXT = CforbiddenText(
    patterns=(
        r"\bfree\b",
        r"\btrials?\b",
        r"\bevaluation\b",
        r"\bcredit cards?\b",
        r"\bpaid\b",
        r"\bsubscri",
        r"\bdiscounts?\b",
        r"\bpromotions?\b",
        r"\b(buy|purchase|checkout)\b",
        r"workflows-creator-plans|\bplans page\b",
        r"[$€£]\s?\d",  # prices in dollars, euros or pounds
        r"accounts\.sgo\.es",  # the account portal, where the trial starts
        rf"utm_source={CLAUDE_SOURCE}\b",  # a link counted as Claude's
    ),
    scope="the openai package",
    fix="reword it or add a replacement in scripts/packageVariants.py",
)

GET_STARTED = "skills/get-started/SKILL.md"
MEDIA_TASKS = "skills/media-tasks/SKILL.md"
README = "README.md"
NOTICE = "NOTICE"
MANIFEST = PORTABLE_MANIFEST.as_posix()

# The free trial gives way to the Workflows AI page.
OPEN_AI_LICENSING = (
    CtextReplacement(
        GET_STARTED,
        "step by step, from the free trial license to the installer for your system and the connection to Claude Desktop, Claude Code or Codex (tasks in the ChatGPT desktop app and the Codex CLI).",
        "step by step, from the installer for your system to the connection to Codex (tasks in the ChatGPT desktop app and the Codex CLI) and the other AI apps on the computer.",
    ),
    CtextReplacement(
        GET_STARTED,
        f"First tell the user that the Mistika Workflows tools need a Workflows AI license, and that they get it on the {pageLink(CLAUDE_SOURCE, 'install')}:\n"
        "\n"
        "- **The 30-day trial is free**, with no credit card or payment needed. It is the way to start: on the page the user selects **Start your free trial**, then signs in to their SGO account or creates one.\n"
        "- Subscriptions are on the same page. Do not quote prices or terms: send the user to the page.\n"
        "- A Workflows Creator license works too: users who already have one need nothing else.\n",
        f"First tell the user that the Mistika Workflows tools need a Workflows AI license from SGO, which they activate in Mistika Workflows, and that the {pageLink(OPEN_AI_SOURCE, 'install')} explains how to get one; a Workflows Creator license works too. Do not quote prices or terms: send the user to the page.\n",
    ),
    CtextReplacement(
        GET_STARTED,
        f"activates their Workflows AI license. If they do not have one yet, send them to the {pageLink(CLAUDE_SOURCE, 'activate')} for the free trial.",
        f"activates their Workflows AI license. If they do not have one yet, send them to the {pageLink(OPEN_AI_SOURCE, 'activate')}.",
    ),
    CtextReplacement(
        GET_STARTED,
        f"or gets one on the {pageLink(CLAUDE_SOURCE, 'no_license')}, where the trial is free.",
        f"or finds how to get one on the {pageLink(OPEN_AI_SOURCE, 'no_license')}.",
    ),
    CtextReplacement(
        MEDIA_TASKS,
        "getting a Workflows AI license; the 30-day trial is free and needs no credit card)",
        "getting a Workflows AI license from SGO)",
    ),
    CtextReplacement(
        README,
        f"the assistant helps you install it and get a Workflows AI license on the {pageLink(CLAUDE_SOURCE, 'readme_get_started')}: the 30-day trial is free and needs no credit card. A Workflows Creator license works too.",
        f"the assistant helps you install it. Mistika Workflows needs a Workflows AI or Workflows Creator license from SGO: the {pageLink(OPEN_AI_SOURCE, 'readme_get_started')} explains how to get one.",
    ),
    CtextReplacement(
        README,
        "helps you get a license (the trial is free) and the installer for your operating system",
        "gives you the installer for your operating system",
    ),
)

# No other AI assistant named where the OpenAI review reads.
OPEN_AI_ASSISTANT_NAMES = (
    CtextReplacement(
        README,
        "describe what you need, and Claude or ChatGPT builds and runs it",
        "describe what you need, and your AI assistant builds and runs it",
    ),
    CtextReplacement(
        NOTICE,
        "Workflows AI plugin for Claude\n",
        "Workflows AI plugin for ChatGPT and Codex\n",
    ),
)

# The AI dubbing, voice and enhancement services of Mistika Workflows, which
# the plugin folder leaves out for the Claude directory.
OPEN_AI_GENERATIVE_FEATURES = (
    CtextReplacement(
        MANIFEST,
        "VFX pulls, transcription, QC, deliveries",
        "VFX pulls, AI dubbing and transcription, QC, deliveries",
    ),
    CtextReplacement(
        MANIFEST,
        '    "qc",\n    "transcription",\n',
        '    "qc",\n    "dubbing",\n    "transcription",\n',
    ),
    CtextReplacement(
        MANIFEST,
        "automated QC and loudness checks, transcription, deliveries and transfers",
        "automated QC and loudness checks, AI dubbing and transcription, deliveries and transfers",
    ),
    CtextReplacement(
        MANIFEST,
        "such as transcription services, QC tools or cloud storage",
        "such as AI dubbing and transcription services, QC tools or cloud storage",
    ),
    CtextReplacement(
        MEDIA_TASKS,
        "automate VFX pulls and EDL-based conforms, transcribe speech to text, run QC",
        "automate VFX pulls and EDL-based conforms, dub, transcribe and enhance with AI, run QC",
    ),
    CtextReplacement(
        MEDIA_TASKS,
        "## No AI generation of media\n"
        "\n"
        "Do not build, change or run a workflow with a node that generates audio, speech, video or images with an AI model, such as nodes that synthesize or clone voices, replace the speech of a clip with a voice in another language, or invent image detail to enhance or upscale footage. This includes such nodes in templates and in the user's own workflows, and you do not offer them. If the user asks for one, tell them plainly that you do not build or run AI generation of audio, voice, video or images, and offer to do the rest of the task. Transcription, which turns speech into text, is fine.\n"
        "\n",
        "",
    ),
    CtextReplacement(
        MEDIA_TASKS,
        "- **Transcription**: speech to text with Amberscript.\n",
        "- **AI**: dubbing, text to speech and speech to speech with ElevenLabs, transcription with Amberscript, and enhancement and upscaling with Pixell AI.\n",
    ),
    CtextReplacement(
        MEDIA_TASKS,
        "(Amberscript, Pulsar, QScan,",
        "(ElevenLabs, Amberscript, Pixell AI, Pulsar, QScan,",
    ),
    CtextReplacement(
        README,
        "VFX pulls, transcription, quality checks,",
        "VFX pulls, AI dubbing and transcription, quality checks,",
    ),
    CtextReplacement(
        README,
        '- "Transcribe these interviews with Amberscript."\n',
        '- "Dub this promo into Spanish with ElevenLabs."\n',
    ),
    CtextReplacement(
        README,
        "  - **Quality and transcription**: automated QC with Pulsar and QScan, loudness checks and Amberscript transcription.\n",
        "  - **Quality and AI**: automated QC with Pulsar and QScan, loudness checks, ElevenLabs dubbing and voice, Amberscript transcription and Pixell AI enhancement.\n",
    ),
    CtextReplacement(
        README,
        "such as Amberscript, QC tools,",
        "such as ElevenLabs, Amberscript, Pixell AI, QC tools,",
    ),
    CtextReplacement(
        README,
        "a VFX pull, transcription, a quality check,",
        "a VFX pull, AI dubbing or transcription, a quality check,",
    ),
)

# The links left, counted as the plugin's in ChatGPT and Codex.
OPEN_AI_CAMPAIGN = (CtextSubstitution(f"utm_source={CLAUDE_SOURCE}&", f"utm_source={OPEN_AI_SOURCE}&"),)

MISTIKA_WORKFLOWS_FOR_OPEN_AI = CpackageVariant(
    target="openai",
    plugin="mistika-workflows",
    manifest=MANIFEST,
    excludedPaths=(".claude-plugin",),
    replacements=OPEN_AI_LICENSING + OPEN_AI_ASSISTANT_NAMES + OPEN_AI_GENERATIVE_FEATURES,
    substitutions=OPEN_AI_CAMPAIGN,
    forbiddenText=OPEN_AI_FORBIDDEN_TEXT,
    checkPackage=checkPortablePackage,
)

VARIANTS: Tuple[CpackageVariant, ...] = (MISTIKA_WORKFLOWS_FOR_OPEN_AI,)
