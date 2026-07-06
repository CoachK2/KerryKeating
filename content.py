# -*- coding: utf-8 -*-
"""The Confident Coach v3.0 manuscript.

Single source of truth for build_pdf.py and build_html.py. Edit the book
here, then run the build scripts to regenerate the PDF, the HTML edition,
the prompt pack, and the quick reference card.

Block vocabulary used in front matter "blocks" lists:
    ("p", text)            paragraph
    ("h", text)            sub-heading inside a section
    ("b", [(lead, rest)])  bullet list; lead is bolded, rest is plain
    ("box", text)          monospace prompt/template box
    ("tip", text)          Coach Tip callout
    ("qa", [(q, a)])       question/answer pairs

Cross-references: write [[prompt-id]] anywhere in text and the build
replaces it with that prompt's final number. Numbering is computed from
the order of PARTS, so inserting a prompt never breaks a reference.
"""

META = dict(
    title="The Confident Coach",
    cover_title=["THE CONFIDENT", "COACH"],
    subtitle="35 AI Prompts to Save Time, Get Organized, and Coach With Confidence",
    version="3.0",
    edition="Third Edition",
    year="2026",
    company="Row9 LLC",
    brand_line1="Built by Layup",
    brand_line2="A Row9 LLC Company",
    url="www.k2layup.com",
    site_url="www.kerrykeating.com",
    pdf_title="The Confident Coach v3.0",
    pdf_author="Row9 LLC",
    cover_topics=[
        "Define Your Philosophy", "Season Planning", "Player Development",
        "Parent Communication", "Game Preparation", "Mental Training",
        "Team Culture", "Staff Management", "Program Building",
    ],
    epigraph=(
        "Most high school coaches are running three teams, teaching full time, and "
        "building a program without a staff. You don't need more ideas. You need a "
        "faster way to organize the ones you already have."
    ),
    epigraph2=(
        "The coaches who win consistently aren't the ones with the most ideas. "
        "They're the ones who organize and execute."
    ),
    rights=(
        "No part of this publication may be reproduced, distributed, or transmitted "
        "in any form without prior written permission."
    ),
    license_note="Licensed for personal use by the purchaser.",
)

FRONT = [
    {
        "id": "why",
        "title": "WHY I BUILT THIS",
        "blocks": [
            ("p", "I've spent years around coaches at every level."),
            ("p", "The high school coach might have the hardest job in the sport."),
            ("p", "You're teaching all day. You're managing multiple teams. You're answering parent "
                  "emails at night. And you're expected to build culture, develop players, and win."),
            ("p", "Most coaches don't struggle because they lack knowledge. They struggle because "
                  "they don't have time to organize it."),
            ("p", "You have standards in your head. You have practice plans in your head. You know "
                  "what you want to say after a loss. You just don't always have the hours to "
                  "structure it clearly."),
            ("p", "This book exists to shorten the gap between what you believe and what you execute."),
            ("p", "These prompts are not scripts. They are thinking tools. They help you clarify your "
                  "philosophy, structure your communication, and respond intentionally instead of "
                  "emotionally."),
            ("p", "<b>Clarity builds confidence. Confidence builds leadership.</b><br/>"
                  "You are still the coach. This simply helps you think faster."),
        ],
    },
    {
        "id": "whats-new",
        "title": "WHAT'S NEW IN VERSION 3.0",
        "blocks": [
            ("p", "If you bought an earlier version of The Confident Coach, this update is yours, free."),
            ("p", "Here's what we added based on what coaches told us they needed:"),
            ("b", [
                ("Five new prompts.",
                 "Tryouts and cuts. Mid-season player check-ins. Working with your AD. Injury "
                 "communication. Fundraising and boosters. These are the situations coaches asked "
                 "about most, and now each one has a playbook."),
                ("The Prompt Pack.",
                 "Every prompt in this book now also ships as a plain text file. Open the "
                 "prompt_pack folder that came with your download, tap the prompt you need, and "
                 "copy it straight from your phone. No more fighting a PDF for a clean copy-paste."),
                ("An interactive HTML edition.",
                 "Your download now includes the whole book as a single web page. Search every "
                 "prompt, switch to dark mode for the bus ride home, and copy any prompt with one "
                 "tap."),
                ("A printable quick reference card.",
                 "The lookup table in the back is now also a standalone one-page PDF. Print it and "
                 "tape it inside your practice binder."),
                ("Clickable navigation.",
                 "The table of contents is now clickable and the PDF has bookmarks, so you can jump "
                 "to any prompt from your phone or laptop sidebar."),
                ("Cleanup.",
                 "Fixed the remaining typos, version labels, and awkward line breaks inside the "
                 "prompt boxes."),
            ]),
            ("tip", "If you're new to The Confident Coach, start with the setup guide on the next "
                    "page. If you're a returning coach, skim this page, then jump straight to the "
                    "five new prompts: [[mid-season-check-in]], [[tryouts-cuts]], [[ad-communication]], "
                    "[[injury-response]], and [[fundraising]]."),
        ],
    },
    {
        "id": "setup",
        "title": "GETTING SET UP IN 5 MINUTES",
        "blocks": [
            ("p", "If you've never used AI before, this gets you running in five minutes. We'll cover "
                  "three free tools: ChatGPT, Claude, and Gemini. You only need one. Pick whichever "
                  "feels easiest and stick with it."),
            ("h", "Which one should I pick?"),
            ("p", "Honestly, all three work fine for these prompts. If you want a quick "
                  "recommendation: ChatGPT is the most well-known and easiest to start with. Claude "
                  "tends to write in a more natural, less robotic voice (better for parent emails and "
                  "team letters). Gemini works well if you already have a Google account. You can't "
                  "go wrong."),
            ("h", "OPTION 1: CHATGPT"),
            ("b", [
                ("Step 1.", "Go to chatgpt.com in your phone or computer browser."),
                ("Step 2.", "Sign up with your email or Google account. It's free. Skip the paid "
                            "version for now."),
                ("Step 3.", "Once you're in, you'll see a message box at the bottom of the screen. "
                            "That's where you paste the prompts."),
                ("Step 4.", "On your phone, download the ChatGPT app from the App Store or Google Play."),
            ]),
            ("h", "OPTION 2: CLAUDE"),
            ("b", [
                ("Step 1.", "Go to claude.ai in your phone or computer browser."),
                ("Step 2.", "Sign up with your email or Google login. The free tier works fine."),
                ("Step 3.", "You'll see a message box asking how Claude can help. That's where you paste."),
                ("Step 4.", "Mobile: search Claude in the App Store or Google Play."),
            ]),
            ("h", "OPTION 3: GEMINI"),
            ("b", [
                ("Step 1.", "Go to gemini.google.com in your browser."),
                ("Step 2.", "Sign in with your Google account. If you have Gmail, you already have this."),
                ("Step 3.", "The message box is at the bottom. Paste your prompt there."),
                ("Step 4.", "Built into the Google app on Android. On iPhone, search Google Gemini "
                            "in the App Store."),
            ]),
            ("h", "THE BASIC WORKFLOW"),
            ("p", "Every prompt in this book works the same way. Once you have your tool open:"),
            ("b", [
                ("1.", "Open the prompt in this book or in the prompt_pack folder on your phone or laptop."),
                ("2.", "Copy the prompt text."),
                ("3.", "Paste it into ChatGPT, Claude, or Gemini."),
                ("4.", "Replace the [bracketed text] with your actual details before pressing send."),
                ("5.", "Read what comes back. If it's good, save it. If it's not, ask the AI to refine it."),
            ]),
            ("tip", "Don't worry about getting the brackets perfect the first time. Type whatever "
                    "you have. The AI is good at working with messy input. Your details, even rough "
                    "ones, are always better than leaving them blank."),
            ("h", "QUICK ANSWERS TO COMMON QUESTIONS"),
            ("qa", [
                ("Do I need to pay for the paid version?",
                 "No. The free version of any of these tools works for every prompt in this book."),
                ("Will the AI remember what I told it last time?",
                 "Inside the same chat, yes. If you start a new chat, no. That's why we recommend "
                 "keeping one long-running chat for your coaching, so the AI builds context over time."),
                ("Is this safe to use? Should I be worried about privacy?",
                 "Don't paste anything you wouldn't want a coworker to read. No private health info, "
                 "no full names of minors with sensitive details. Use first names or initials when "
                 "in doubt."),
                ("What if the response is wrong or weird?",
                 "Just tell the AI. Type something like \"That's too long, give me a shorter "
                 "version\" or \"That doesn't sound like a coach, make it more direct.\" It will fix it."),
                ("How long does each prompt take?",
                 "Most prompts give you a usable response in 30 seconds. Refining it takes another "
                 "minute or two."),
            ]),
        ],
    },
    {
        "id": "make-work",
        "title": "HOW TO MAKE THESE PROMPTS WORK FOR YOU",
        "blocks": [
            ("p", "Most coaches who download a prompt book use it once, get a generic answer, and "
                  "never go back. Here's how to make sure that's not you."),
            ("h", "WHAT GOOD OUTPUT LOOKS LIKE"),
            ("p", "A good response from any of these prompts has three things:"),
            ("b", [
                ("It sounds like you, not a robot.",
                 "If it uses words you'd never say (\"synergy,\" \"unlock potential,\" \"holistic "
                 "approach\"), it's not done."),
                ("It's specific to your situation.",
                 "If it could be sent to any coach in the country, you didn't put enough in the "
                 "brackets. Generic in, generic out."),
                ("It's actionable.",
                 "You should be able to use it tomorrow. If it's full of vague ideas, ask for more "
                 "concrete."),
            ]),
            ("h", "THE ITERATION LOOP"),
            ("p", "The first response is rarely the final one. That's normal. Real value comes from "
                  "the back and forth. Here are the lines that fix almost any bad output:"),
            ("b", [
                ("If it's too generic:",
                 "\"Make this more specific to my situation. Reference [the detail you want "
                 "emphasized] more directly.\""),
                ("If it's too long:",
                 "\"Cut this in half. Keep only the most important parts.\""),
                ("If it doesn't sound like you:",
                 "\"Rewrite this in a more direct, no-fluff voice. Like a coach talking, not a "
                 "consultant writing.\""),
                ("If you want options:",
                 "\"Give me three different versions: one direct, one more empathetic, one shorter.\""),
                ("If something is missing:",
                 "\"You missed [topic]. Add a section on that.\""),
                ("If you want it deeper:",
                 "\"Go deeper on [section]. I need more detail and concrete examples.\""),
            ]),
            ("h", "WHEN TO START A NEW CHAT"),
            ("p", "Inside one chat, the AI remembers what you've told it. That's good when you want "
                  "it to keep your philosophy in mind across multiple prompts. But it's bad when "
                  "threads get cluttered or the AI starts confusing different topics."),
            ("p", "Start a new chat when:"),
            ("b", [
                ("", "You're switching topics completely (going from a parent email to a practice plan)."),
                ("", "The AI starts giving worse answers or repeating itself."),
                ("", "You want a fresh take without prior context influencing the response."),
            ]),
            ("h", "BUILD YOUR LIBRARY"),
            ("p", "When you get a great response, save it. The best coaches who use this book treat "
                  "it like a personal playbook that gets stronger every season."),
            ("p", "What to save:"),
            ("b", [
                ("", "Your final coaching philosophy (Prompt [[core-philosophy]]). Reference this in "
                     "every other prompt."),
                ("", "Your team rules and standards (Prompt [[team-rules]]). Print and post."),
                ("", "Your pre-season parent meeting agenda (Prompt [[parent-meeting]]). Use it "
                     "every season."),
                ("", "Your tough conversation framework with player names (Prompt [[tough-conversation]])."),
                ("", "Your scouting report template (Prompt [[scouting-report]])."),
            ]),
            ("p", "Save them in a Google Doc, Notes app, or notebook. Whatever you'll actually open again."),
            ("tip", "Start with Prompt [[core-philosophy]] (Core Philosophy Builder) before anything "
                    "else. Save the output. Then when you use any other prompt, paste your philosophy "
                    "at the top so the AI keeps your voice and values consistent across everything "
                    "you do."),
        ],
    },
    {
        "id": "sound-like-you",
        "title": "SETTING UP YOUR AI TO SOUND LIKE YOU",
        "blocks": [
            ("p", "The biggest reason AI output sounds robotic is that the tool doesn't know who you "
                  "are. Every tool has a settings area where you can tell it once, then it remembers "
                  "across every chat. Five minutes here saves you hours of \"make it sound more like "
                  "me\" later."),
            ("h", "THE STARTER TEMPLATE"),
            ("p", "Copy this and paste it into the settings area of whichever tool you use. Edit the "
                  "bracketed parts. This is the foundation. You can always add more later."),
            ("box", "I am a basketball coach. I run [varsity, JV, freshman, etc.] at [school name "
                    "or just \"a public high school\"]. I've been coaching for [X years].\n"
                    "\n"
                    "When you write things for me:\n"
                    "- Write in a direct, no-fluff voice. Like a coach talking, not a consultant writing.\n"
                    "- Use short sentences. Avoid corporate words like \"synergy,\" \"unlock,\" \"holistic.\"\n"
                    "- Don't use em dashes. Use periods or commas instead.\n"
                    "- Don't start sentences with \"As a coach\" or \"In the world of basketball.\"\n"
                    "- When I ask for a letter, email, or speech, sound like a person, not a template.\n"
                    "- If something I ask for is unclear, ask me a question instead of guessing.\n"
                    "\n"
                    "My coaching philosophy: [paste your output from the Core Philosophy Builder "
                    "prompt here once you've done it]\n"
                    "\n"
                    "Topics I'll ask about most: practice planning, parent communication, player "
                    "development, game prep, halftime talks, post-game responses, team culture, "
                    "and off-season planning."),
            ("tip", "You don't have to fill in your philosophy on day one. Use the template without "
                    "it, then come back and update after you've run Prompt [[core-philosophy]]. Each "
                    "update makes every future response sharper."),
            ("h", "CHATGPT: CUSTOM INSTRUCTIONS"),
            ("b", [
                ("Step 1.", "Open Settings from your profile menu (your name or initials)."),
                ("Step 2.", "Look for Personalization or Customize ChatGPT. The name moves around "
                            "between versions, but it's always in Settings."),
                ("Step 3.", "You'll see a box asking what ChatGPT should know about you. Paste the "
                            "starter template there."),
                ("Step 4.", "In the box asking how ChatGPT should respond, paste: \"Match my voice. "
                            "Direct, no-fluff, no em dashes, no corporate words. Ask me a question "
                            "if anything is unclear instead of guessing.\""),
                ("Step 5.", "Save. Every new chat starts with this context."),
            ]),
            ("p", "<b>What this changes:</b> Every new chat already knows you're a coach, knows your "
                  "style preferences, and stops asking you to repeat context. You go straight to the "
                  "work."),
            ("h", "CLAUDE: USER PREFERENCES AND STYLES"),
            ("b", [
                ("Step 1.", "Open Settings from your profile menu, then go to your Profile."),
                ("Step 2.", "Find the box asking what personal preferences Claude should consider "
                            "in responses. Paste the starter template there."),
                ("Step 3.", "Save and you're done. Claude will use this on every chat going forward."),
                ("Step 4.", "Bonus: Claude has a feature called Styles. You can create a style "
                            "called \"Coach voice\" with the same instructions and switch it on for "
                            "any chat."),
            ]),
            ("p", "<b>What this changes:</b> Claude already writes in a more natural voice than most "
                  "tools. Adding your preferences makes it sharper and more personal to you."),
            ("h", "GEMINI: SAVED INFO AND GEMS"),
            ("b", [
                ("Step 1.", "Open Gemini and find the Settings gear icon."),
                ("Step 2.", "Look for Saved Info (sometimes called Personalization or About you). "
                            "Paste the starter template there."),
                ("Step 3.", "Save. Gemini will use this on every conversation going forward."),
                ("Step 4.", "Bonus: Gemini has a feature called Gems (custom assistants). You can "
                            "create a Gem named \"Coach\" with the starter template as the instructions."),
            ]),
            ("p", "<b>What this changes:</b> Gemini will stop giving you the generic \"corporate AI\" "
                  "response and start sounding more like a tool that knows your job."),
            ("h", "WHAT TO DO AND NOT DO IN ANY TOOL"),
            ("p", "Do this:"),
            ("b", [
                ("", "Tell the tool you're a coach. Specify the level (varsity, JV, freshman, youth)."),
                ("", "Tell it the voice you want. Direct, plain, short sentences."),
                ("", "List the words you don't want it to use. (Mine: synergy, unlock, holistic, leverage.)"),
                ("", "Update your settings after you've finished Prompt [[core-philosophy]]. Paste "
                     "your philosophy in."),
                ("", "Re-paste your philosophy at the top of any prompt where it really matters."),
            ]),
            ("p", "Don't do this:"),
            ("b", [
                ("", "Don't put player names, addresses, or sensitive personal info in your settings. "
                     "Settings are saved across every chat. Use roles, not names. (\"My PG\" not "
                     "\"Tyler.\")"),
                ("", "Don't put your school's full name in if you'd rather stay private."),
                ("", "Don't add 50 instructions. Start with the template. Add more only when you "
                     "notice the AI consistently getting one thing wrong."),
                ("", "Don't expect the settings to do everything. Settings just remove the repeat work."),
            ]),
            ("tip", "Once your settings are dialed in, the AI sounds like you almost immediately on "
                    "every new chat. The coaches who skip this step keep wondering why their prompts "
                    "\"don't work as well.\" The settings ARE the difference."),
        ],
    },
    {
        "id": "how-to-use",
        "title": "HOW TO USE THIS BOOK",
        "blocks": [
            ("p", "This playbook contains 35 ready-to-use prompts designed for basketball coaches. "
                  "Each one is a template. Copy it, fill in your details, paste it into ChatGPT, "
                  "Claude, or Gemini, and get personalized output for your program."),
            ("h", "HOW EACH PROMPT IS BUILT"),
            ("b", [
                ("Use Case", "When and why to reach for this prompt."),
                ("Why This Matters", "What problem this is solving and what's at stake if you skip it."),
                ("The Prompt", "Copy-paste ready. Brackets are where you fill in your details."),
                ("What Good Output Looks Like", "A short example so you know if you got a usable response."),
                ("How to Iterate", "What to say if the first answer isn't there yet."),
                ("Coach Tip", "One sharp piece of advice to make this prompt work harder."),
            ]),
            ("h", "WHO THIS IS FOR"),
            ("p", "This was built with the high school basketball coach in mind. The coach who's "
                  "teaching all day, managing multiple levels, and answering parent emails at night."),
            ("p", "But the prompts work for any basketball coach at any level. Youth, AAU, college "
                  "assistants, and head coaches at any level will find these useful. The brackets let "
                  "you customize for your situation, whether you're coaching 8-year-olds or "
                  "first-year college players."),
            ("h", "THE [BRACKETS] ARE FOR YOU"),
            ("p", "Throughout each prompt, you'll see sections in [brackets]. These are the most "
                  "important parts. They're where YOU show up. Your context, your players, your "
                  "experience, your voice."),
            ("p", "AI is your assistant, not your replacement. The more of yourself you put into the "
                  "brackets, the more the output sounds like you, not a robot. Your team needs to "
                  "hear their coach, not a generic template."),
            ("tip", "You are still the coach. AI helps you organize your thoughts, structure your "
                    "message, and save time. But the philosophy, the relationships, and the voice "
                    "are yours. Every bracket is a chance to make sure it stays that way."),
        ],
    },
]

# ---------------------------------------------------------------------------
# Parts and prompts. Prompt numbers are assigned at build time from order.
# ---------------------------------------------------------------------------

PARTS = [
    {
        "numeral": "I",
        "title": "COACHING PHILOSOPHY AND CULTURE",
        "tagline": "Define what you stand for and build it into everything",
        "prompts": [
            {
                "id": "core-philosophy",
                "title": "Core Philosophy Builder",
                "use_case": "Define your non-negotiables and what you stand for as a coach.",
                "why": [
                    "Your coaching philosophy is the foundation of everything else. It guides "
                    "decisions in practice, in games, in player conversations, and in moments of "
                    "adversity. If you don't define it, every other prompt in this book gives you "
                    "generic output. If you do define it, every other prompt becomes ten times "
                    "sharper because the AI knows what you stand for.",
                ],
                "prompt": (
                    "I am a basketball coach building my coaching philosophy.\n"
                    "I want it to be clear, memorable, and guide every decision I make.\n"
                    "\n"
                    "Help me define:\n"
                    "\n"
                    "CORE VALUES (3-5 pillars):\n"
                    "What matters most to me as a coach? For each value, define:\n"
                    "- What it means in basketball terms\n"
                    "- What it looks like in practice\n"
                    "- What it looks like in games\n"
                    "- How I measure it\n"
                    "- How I reinforce it\n"
                    "\n"
                    "NON-NEGOTIABLES:\n"
                    "What behaviors or attitudes will not be tolerated on my team?\n"
                    "\n"
                    "PROMISES TO PLAYERS:\n"
                    "What can every player expect from me as their coach?\n"
                    "\n"
                    "MY COACHING IDENTITY:\n"
                    "Complete this: My teams are known for...\n"
                    "\n"
                    "Current thoughts:\n"
                    "[Share what you value, what frustrates you, what you want your legacy to be]"
                ),
                "good": (
                    "You should walk away with 3 to 5 clear pillars that you could explain to a "
                    "player in one sentence each. Something like: Coachability, meaning can you "
                    "take feedback and apply it the next rep, not the next week. If your pillars "
                    "feel vague (\"hard work,\" \"teamwork,\" \"effort\"), push the AI to make them "
                    "specific to your program."
                ),
                "iterate": [
                    ("If the pillars feel like every other coach's",
                     "These pillars sound generic. Make them more specific to what makes my program different."),
                    ("If the language is too corporate",
                     "Rewrite this in plain coach language. Like I'd actually say it in a huddle."),
                    ("If you want a tagline version",
                     "Now give me a one-line summary of my philosophy that I could put on a shirt."),
                ],
                "tip": "Once you build your philosophy, save the output. Paste it at the top of "
                       "every other prompt in this book. That's how the AI keeps your voice "
                       "consistent across everything.",
            },
            {
                "id": "season-letter",
                "title": "Season Philosophy Letter to Team",
                "use_case": "First team meeting. Set the tone, expectations, and culture for the year.",
                "why": [
                    "Your first team meeting sets the temperature for the whole season. A clear "
                    "letter does three things: tells players who you are as a coach, tells them who "
                    "they need to be as a team, and creates a document you can both refer back to "
                    "when things get hard in February.",
                ],
                "prompt": (
                    "I am writing a letter to my basketball team for our first meeting.\n"
                    "I want to set the tone for our season.\n"
                    "\n"
                    "Help me write a letter that includes:\n"
                    "\n"
                    "WHO WE ARE: Our identity, what we will be known for, what makes us different\n"
                    "\n"
                    "WHAT I EXPECT:\n"
                    "- Practice standards\n"
                    "- Game day behavior\n"
                    "- Academic and classroom expectations\n"
                    "- How we treat each other\n"
                    "\n"
                    "WHAT YOU CAN EXPECT FROM ME:\n"
                    "- How I will coach you\n"
                    "- How I will support your growth\n"
                    "- When I will be tough and when I will be supportive\n"
                    "\n"
                    "OUR GOALS: Team goals and individual goals\n"
                    "\n"
                    "THE CHALLENGE: End with a call to action. What are we committing to?\n"
                    "\n"
                    "My coaching style: [describe how you coach]\n"
                    "Our team context: [returning players, strengths, areas to grow]\n"
                    "Our program history: [where we have been, where we are going]"
                ),
                "good": (
                    "A one to two page letter that sounds like you, not a corporate memo. It should "
                    "make a 15-year-old feel something. The best letters are short on inspirational "
                    "quotes and long on specific commitments."
                ),
                "iterate": [
                    ("If it's too long",
                     "Cut this down to one page. Keep only the most important commitments."),
                    ("If it sounds like a press release",
                     "Make this sound like a coach talking to his players. Use shorter sentences."),
                    ("If you want a spoken version",
                     "Now give me a 90-second version I can read out loud at the first meeting."),
                ],
                "tip": "Read this letter out loud at the first team meeting. Then hand each player "
                       "a copy. Have them sign it. The signature isn't a contract. It's a "
                       "commitment moment they'll remember.",
            },
            {
                "id": "team-rules",
                "title": "Team Rules and Standards (Player-Driven)",
                "use_case": "Create team rules WITH players, not TO players.",
                "why": [
                    "Rules players help create are rules they actually follow. Coach-imposed rules "
                    "get followed when you're watching. Player-built standards get enforced by "
                    "teammates when you're not in the room. That's the difference between rules "
                    "and culture.",
                ],
                "prompt": (
                    "I want my basketball team to create our own rules and standards together.\n"
                    "This increases buy-in and ownership.\n"
                    "\n"
                    "Help me design a team meeting where we cover:\n"
                    "\n"
                    "DISCUSSION QUESTIONS:\n"
                    "- What kind of team do we want to be?\n"
                    "- What behaviors help us win? What behaviors hurt us?\n"
                    "- How should we handle conflict?\n"
                    "- What should consequences look like?\n"
                    "\n"
                    "CATEGORIES TO DEFINE:\n"
                    "- Practice standards (effort, focus, communication)\n"
                    "- Game day standards (warm-up, bench behavior, supporting teammates)\n"
                    "- Off-court standards (academics, social media, representing the program)\n"
                    "- Teammate standards (how we treat each other)\n"
                    "\n"
                    "ACCOUNTABILITY SYSTEM:\n"
                    "- Who holds whom accountable?\n"
                    "- What happens when standards are not met?\n"
                    "- How do we course-correct without destroying trust?\n"
                    "\n"
                    "DOCUMENT IT: Create a Team Contract that every player signs.\n"
                    "\n"
                    "Our team context: [age level, returning players, past culture issues]"
                ),
                "good": (
                    "A meeting agenda with discussion prompts you can run in 45 to 60 minutes. The "
                    "output should include the questions you ask, how you facilitate, and a draft "
                    "of the team contract."
                ),
                "iterate": [
                    ("If the agenda is too long",
                     "Trim this to 45 minutes. We won't have more time than that."),
                    ("If you want it more facilitated",
                     "Give me the exact questions to ask and what to do with the answers. I want to facilitate, not lecture."),
                    ("If you want a printable contract",
                     "Now write the final one-page team contract based on common answers from this kind of discussion."),
                ],
                "tip": "Have your seniors lead the discussion. You facilitate. Peer accountability "
                       "is more powerful than coach-imposed rules. The seniors will set a higher "
                       "bar than you would have.",
            },
        ],
    },
    {
        "numeral": "II",
        "title": "PLAYER COMMUNICATION",
        "tagline": "Connect with every player through intentional conversations",
        "prompts": [
            {
                "id": "development-plan",
                "title": "Individual Player Development Plan",
                "use_case": "One-on-one conversations about each player's growth path.",
                "why": [
                    "Every player deserves to know exactly what they need to work on, what's "
                    "expected of them, and what their path forward looks like. Vague conversations "
                    "create vague effort. Specific plans create specific improvement.",
                ],
                "prompt": (
                    "I am meeting with [player name] to discuss their development plan.\n"
                    "I want this conversation to be honest, motivating, and actionable.\n"
                    "\n"
                    "Help me structure the conversation:\n"
                    "\n"
                    "CURRENT STATE: Strengths, growth areas, role on the team\n"
                    "DEVELOPMENT GOALS: Skill goals, physical goals, mental and leadership goals\n"
                    "THE PLAN: In-season focus, off-season work, resources available\n"
                    "COLLEGE OR NEXT LEVEL: What do college coaches need to see? (if applicable)\n"
                    "OBSTACLES: What might get in their way? How do we overcome them?\n"
                    "CHECK-INS: How often will we revisit this plan?\n"
                    "\n"
                    "Player context:\n"
                    "[Grade, position, strengths, weaknesses, attitude, goals]"
                ),
                "good": (
                    "A conversation outline that walks through each section with talking points. "
                    "You should get specific skill goals (not \"improve shooting\" but \"raise free "
                    "throw percentage from 62% to 75%\"), concrete drills, and clear check-in dates."
                ),
                "iterate": [
                    ("If goals feel vague",
                     "Make the goals measurable. Numbers, not adjectives."),
                    ("If you want it shorter for the player",
                     "Now give me a one-page summary I can hand to the player after our meeting."),
                    ("If the player is younger",
                     "Adjust this for a 14-year-old who hasn't had a development conversation before. Keep the goals to 3."),
                ],
                "tip": "Don't do this for one player. Do it for every player on your roster, even "
                       "the ones who barely play. Every kid deserves a path. When a parent asks "
                       "about playing time, you have a documented plan you can point to.",
            },
            {
                "id": "tough-conversation",
                "title": "Tough Conversation Framework",
                "use_case": "Addressing behavior, effort, or attitude issues.",
                "why": [
                    "The conversations you'd rather not have are often the most important ones. "
                    "Most coaches either avoid them (and lose the locker room) or overheat them "
                    "(and lose the player). This framework helps you be direct without being "
                    "destructive.",
                ],
                "prompt": (
                    "I need to have a difficult conversation with [player] about [issue].\n"
                    "I want to be direct but not destroy our relationship.\n"
                    "\n"
                    "Help me structure this conversation:\n"
                    "\n"
                    "PREPARE:\n"
                    "- What specifically happened? (facts, not feelings)\n"
                    "- Why does it matter? (impact on team, development, standards)\n"
                    "- What do I want to happen next?\n"
                    "\n"
                    "THE CONVERSATION:\n"
                    "- State the Facts: Here is what I observed...\n"
                    "- Explain the Impact: Here is why it matters...\n"
                    "- Ask Their Perspective: Help me understand your side\n"
                    "- Set Clear Expectations: Here is what needs to change...\n"
                    "- Offer Support: Here is how I will help you...\n"
                    "- Consequences: If this continues...\n"
                    "\n"
                    "FOLLOW-UP: How will I know if it's improving? When do we check in?\n"
                    "\n"
                    "Situation details:\n"
                    "[What happened, player history, what you have tried, what is at stake]"
                ),
                "good": (
                    "A conversation script that's short on speeches and long on questions. The best "
                    "output gives you the actual sentences you'd say and includes pauses to listen."
                ),
                "iterate": [
                    ("If it sounds like a lecture",
                     "Cut my talking in half. Add more questions where I just listen."),
                    ("If it's too soft",
                     "This is too gentle for the situation. Make me more direct without being harsh."),
                    ("If you want to roleplay it",
                     "Play the player. I'll start the conversation. Push back like a 17-year-old would."),
                ],
                "tip": "Ask their perspective BEFORE you jump to consequences. You may learn "
                       "something that changes your approach entirely. Most coaches go in with the "
                       "verdict already decided. The best ones go in with a question.",
            },
            {
                "id": "mid-season-check-in",
                "title": "Mid-Season Player Check-In",
                "new_in_v3": True,
                "use_case": "The 10-minute conversation that keeps every player bought in through the grind.",
                "why": [
                    "By mid-season, roles have hardened. Your starters know where they stand. Your "
                    "bench is quietly doing the math on their minutes. This is when locker rooms "
                    "split, and it almost never announces itself. A short individual check-in with "
                    "every player, especially the ones who don't play much, is the cheapest culture "
                    "insurance you can buy.",
                ],
                "prompt": (
                    "I am doing mid-season check-ins with every player on my roster.\n"
                    "Each conversation is about 10 minutes. I want players to leave feeling seen,\n"
                    "clear on their role, and clear on what could change it.\n"
                    "\n"
                    "Help me build a check-in structure:\n"
                    "\n"
                    "OPEN: One question that gets them talking, not nodding\n"
                    "ROLE CHECK: Here is your role right now and why it matters to the team\n"
                    "PROGRESS: One thing they have clearly improved since day one\n"
                    "PATH: The one or two specific things that would earn them more\n"
                    "(minutes, touches, a bigger role)\n"
                    "THEIR TURN: What do you need from me that you are not getting?\n"
                    "CLOSE: One commitment from each of us before the next check-in\n"
                    "\n"
                    "Give me versions for three player types:\n"
                    "- The starter who is comfortable and needs a push\n"
                    "- The rotation player fighting for minutes\n"
                    "- The bench player who barely plays and may be losing belief\n"
                    "\n"
                    "My roster context: [record, morale, players you are worried about]"
                ),
                "good": (
                    "Three short conversation guides you could run between drills at practice. The "
                    "bench player version should be the most specific. That's the kid deciding this "
                    "week whether to come back next season."
                ),
                "iterate": [
                    ("If it feels like a performance review",
                     "Make this warmer. It's a conversation between a coach and a kid, not an HR meeting."),
                    ("If the role talk is too vague",
                     "For the rotation player, give me exact words to explain why he isn't starting without crushing him."),
                    ("If you're short on time",
                     "Compress this to 5 minutes per player. What do I cut?"),
                ],
                "tip": "Schedule these in week 6 or 7, before the losing streak or the playing-time "
                       "email, not after. A check-in that happens before the problem reads as care. "
                       "The same conversation after the problem reads as damage control.",
            },
        ],
    },
    {
        "numeral": "III",
        "title": "SEASON PLANNING AND ORGANIZATION",
        "tagline": "Win the season before it starts with intentional preparation",
        "prompts": [
            {
                "id": "tryouts-cuts",
                "title": "Tryouts, Cuts, and Roster Decisions",
                "new_in_v3": True,
                "use_case": "Run a fair tryout, pick the right roster, and handle the hardest conversation of the year.",
                "why": [
                    "Nothing shapes your season, or your reputation in the community, like how you "
                    "run tryouts and deliver cuts. A sloppy tryout breeds all-season doubt about "
                    "your fairness. A rushed cut conversation creates an enemy family for four "
                    "years. Clear criteria, documented evaluations, and a humane cut conversation "
                    "protect the kid, the program, and you.",
                ],
                "prompt": (
                    "I am planning basketball tryouts and will have to make cuts.\n"
                    "I want the process to be fair, documented, and defensible,\n"
                    "and I want the cut conversations to be honest and humane.\n"
                    "\n"
                    "Help me build:\n"
                    "\n"
                    "EVALUATION CRITERIA: Skill, athleticism, basketball IQ, coachability,\n"
                    "attitude, effort. How do I weight them for my program?\n"
                    "\n"
                    "TRYOUT STRUCTURE: [number] days, [number] players trying out,\n"
                    "[number] roster spots. Drills and scrimmage formats that reveal the\n"
                    "criteria above, plus a simple scoring sheet my assistants and I can use.\n"
                    "\n"
                    "THE BUBBLE: How to handle the last 2-3 spots. Tiebreakers.\n"
                    "When to keep a younger player over a senior.\n"
                    "\n"
                    "THE CUT CONVERSATION: A short, honest, face-to-face script that:\n"
                    "- Tells them the decision in the first two sentences\n"
                    "- Gives one or two real reasons, not a list of everything wrong\n"
                    "- Tells them specifically what to work on if they want to try again\n"
                    "- Ends with genuine respect for trying out\n"
                    "\n"
                    "PARENT FOLLOW-UP: What I say when the parent emails or calls about the cut\n"
                    "\n"
                    "My program context: [levels, roster sizes, school expectations, past issues]"
                ),
                "good": (
                    "A complete tryout plan with a printable scoring sheet, clear criteria weights, "
                    "and a cut conversation script under 90 seconds. The script should deliver the "
                    "decision immediately. Making a kid wait through a preamble is the cruelest "
                    "part of most cut conversations."
                ),
                "iterate": [
                    ("If the criteria feel generic",
                     "Weight these criteria for a program that values [defense/pace/culture] above everything."),
                    ("If the cut script sounds cold",
                     "Rewrite the cut conversation for a freshman I genuinely want back next year."),
                    ("If you fear the parent response",
                     "Now draft my reply to a parent who emails demanding to know why their kid was cut."),
                ],
                "tip": "Cut face-to-face, never by a list on a door. It costs you one hard "
                       "afternoon and buys you years of credibility. The kids you cut well come "
                       "back out next year. The kids you cut badly take five friends with them.",
            },
            {
                "id": "master-plan",
                "title": "Pre-Season Master Plan",
                "use_case": "Organize your entire season before first practice.",
                "why": [
                    "Most coaches plan game-to-game, then wonder why their team peaks in November "
                    "and dies in February. A master plan thinks in phases. The teams that win in "
                    "March were planned in October.",
                ],
                "prompt": (
                    "I am planning our basketball season. Help me create a master plan.\n"
                    "\n"
                    "SEASON OVERVIEW:\n"
                    "First practice: [date] | First game: [date]\n"
                    "Key games or tournaments: [list dates]\n"
                    "Break periods: [holidays, exams] | Playoffs: [date]\n"
                    "\n"
                    "Help me plan four phases:\n"
                    "\n"
                    "PHASE 1 - PRE-SEASON: Conditioning, fundamentals, system install,\n"
                    "team building\n"
                    "PHASE 2 - EARLY SEASON: Implementing system, building confidence,\n"
                    "setting rotation\n"
                    "PHASE 3 - MID-SEASON: Adjustments, maintaining energy, addressing\n"
                    "weaknesses\n"
                    "PHASE 4 - LATE SEASON AND PLAYOFFS: Peaking, championship mentality,\n"
                    "clutch preparation\n"
                    "\n"
                    "YEAR-ROUND: Post-season evaluation, off-season development, summer training\n"
                    "\n"
                    "Our team context: [team, schedule difficulty, personnel, goals]"
                ),
                "good": (
                    "A four-phase plan with specific focus areas, key dates, and what gets "
                    "installed when. You should see what to teach in week 1 vs week 6, when to "
                    "back off conditioning, and how to peak for playoffs."
                ),
                "iterate": [
                    ("If you want a calendar view",
                     "Now lay this out as a week-by-week calendar from first practice to playoffs."),
                    ("If you want it shorter",
                     "Give me the one-page summary with just the phase, dates, and top 3 priorities."),
                    ("If you want practice priorities",
                     "For each phase, give me the top 3 things every practice should include."),
                ],
                "tip": "Print the master plan and pin it where you'll see it every day. The point "
                       "isn't to follow it perfectly. It's to remember the bigger picture when "
                       "you're tempted to get reactive.",
            },
            {
                "id": "practice-planning",
                "title": "Practice Planning Template",
                "use_case": "Build efficient, purposeful practices.",
                "why": [
                    "Bad practices waste your players' time and your own. Good practices have a "
                    "purpose for every minute. The difference between a 90-minute practice that "
                    "feels like 60 and one that feels like 3 hours is structure.",
                ],
                "prompt": (
                    "I am planning basketball practice for [date or phase of season].\n"
                    "I want every minute to be purposeful.\n"
                    "\n"
                    "PRACTICE DETAILS:\n"
                    "Duration: [time] | Season phase: [phase]\n"
                    "Days until next game: [number] | Team needs: [what we need]\n"
                    "\n"
                    "Help me structure:\n"
                    "\n"
                    "WARM-UP (10-15 min): Dynamic stretching, skill work, energy setting\n"
                    "SKILL DEVELOPMENT (20-30 min): Individual work, teaching emphasis\n"
                    "TEAM CONCEPTS (20-30 min): Offensive focus, defensive focus, situations\n"
                    "COMPETITIVE (15-25 min): Scrimmaging with emphasis and constraints\n"
                    "CONDITIONING OR CULTURE (10-15 min): Finish strong, culture moment\n"
                    "\n"
                    "KEYS: Most important teaching point, energy level needed, who needs\n"
                    "extra attention\n"
                    "\n"
                    "Current team state: [How is the team doing? What needs work?]"
                ),
                "good": (
                    "A minute-by-minute practice plan with clear segments. You should be able to "
                    "print it and hand it to an assistant."
                ),
                "iterate": [
                    ("If you want specific drills",
                     "Replace the generic drill descriptions with named drills I can run."),
                    ("If you want it for a specific opponent",
                     "Adjust this practice plan to prepare for [opponent] who runs [their main set]."),
                    ("If you want it player-specific",
                     "Add notes on what each rotation player should focus on during this practice."),
                ],
                "tip": "Build a few practice templates per phase (early season, mid-season, "
                       "playoff prep) and reuse them. Don't build from scratch every day. The "
                       "structure is the same. Only the details change.",
            },
        ],
    },
    {
        "numeral": "IV",
        "title": "PARENT AND EXTERNAL COMMUNICATION",
        "tagline": "Set expectations early and communicate with confidence",
        "prompts": [
            {
                "id": "parent-meeting",
                "title": "Pre-Season Parent Meeting Script",
                "use_case": "Set expectations with parents to prevent issues all season.",
                "why": [
                    "Most parent problems can be prevented, not just managed. The 30 minutes you "
                    "spend in September is worth 30 hours of drama avoided in January.",
                ],
                "prompt": (
                    "I am holding a pre-season meeting with basketball parents.\n"
                    "Help me create a meeting agenda covering:\n"
                    "\n"
                    "WELCOME AND PHILOSOPHY: Who I am, what our program stands for\n"
                    "EXPECTATIONS FOR PLAYERS: Attendance, academics, behavior, representation\n"
                    "\n"
                    "EXPECTATIONS FOR PARENTS:\n"
                    "- 24-hour rule (wait 24 hours before contacting me after a game)\n"
                    "- How to communicate concerns (email or meetings, NOT during or after games)\n"
                    "- Playing time philosophy (earned, not given)\n"
                    "\n"
                    "PLAYING TIME - Address directly:\n"
                    "How it is determined, how players can earn more, why I cannot discuss it\n"
                    "publicly\n"
                    "\n"
                    "THE ASK: Trust the process, support all players, model good sportsmanship\n"
                    "\n"
                    "My coaching approach: [your style]\n"
                    "Common parent issues to prevent: [past problems]"
                ),
                "good": (
                    "A meeting agenda you can run in 45 to 60 minutes. The script should cover the "
                    "topics with specific language for the awkward parts (playing time, the "
                    "24-hour rule)."
                ),
                "iterate": [
                    ("If the playing time section is too soft",
                     "Make the playing time section more direct."),
                    ("If you want a handout",
                     "Now create a one-page handout I can give parents that summarizes the rules."),
                    ("If you want Q&A prep",
                     "Give me the 5 questions parents are most likely to ask, and how I should answer."),
                ],
                "tip": "Hand parents a printed copy of the playing time and communication "
                       "policies. When the issue comes up later (and it will), you can refer them "
                       "back to the document they received in September. Documentation is your "
                       "best friend.",
            },
            {
                "id": "ad-communication",
                "title": "Communicating with Your AD and Administration",
                "new_in_v3": True,
                "use_case": "Build the administrative relationship you'll need before the day you need it.",
                "why": [
                    "When a parent goes over your head, and eventually one will, the outcome was "
                    "decided months earlier by whether your AD already knew your side of the "
                    "story. Coaches who only talk to administration when there's a problem are "
                    "strangers asking for favors. A short, consistent communication rhythm makes "
                    "your AD your advocate instead of your judge.",
                ],
                "prompt": (
                    "I want to build a strong working relationship with my athletic director\n"
                    "and school administration, and keep them informed all season.\n"
                    "\n"
                    "Help me create:\n"
                    "\n"
                    "SEASON KICKOFF BRIEF: A one-page pre-season summary for my AD covering\n"
                    "my philosophy, team goals, key policies (playing time, communication,\n"
                    "discipline), and what I will do when a parent escalates\n"
                    "\n"
                    "MONTHLY UPDATE TEMPLATE: A short email format covering record, player\n"
                    "wins on and off the court, upcoming needs, and any brewing situations\n"
                    "they should hear about from me first\n"
                    "\n"
                    "THE HEADS-UP EMAIL: A template for flagging a situation early\n"
                    "(angry parent, discipline issue, injury) with facts, what I have done,\n"
                    "and what I need from them\n"
                    "\n"
                    "ASKING FOR RESOURCES: How to make the case for [budget item, facility\n"
                    "time, assistant stipend] with the program data that justifies it\n"
                    "\n"
                    "My situation: [school size, AD relationship today, past friction, goals]"
                ),
                "good": (
                    "Ready-to-send templates, each under 200 words. The heads-up email matters "
                    "most: it should state facts without editorializing, show you've already "
                    "acted, and make the ask specific. ADs remember the coaches who never "
                    "surprised them."
                ),
                "iterate": [
                    ("If the updates feel like homework",
                     "Cut the monthly update to 5 bullet points I can fill in from my phone in 3 minutes."),
                    ("If a situation is live right now",
                     "Help me write the heads-up email about [situation] to send today."),
                    ("If you're making a budget ask",
                     "Build the one-page case for [item] using participation numbers, safety, and program growth."),
                ],
                "tip": "Send the monthly update even when nothing is wrong. Especially when "
                       "nothing is wrong. The whole play is that when your name shows up in your "
                       "AD's inbox, it's routine and positive, so the one urgent email lands with "
                       "credibility already banked.",
            },
            {
                "id": "recruiting",
                "title": "Recruiting Communication for College Coaches",
                "use_case": "Helping players connect with college programs.",
                "why": [
                    "Most high school players have no idea how to talk to a college coach. They "
                    "send the same generic email to 30 schools and wonder why they don't hear "
                    "back. Teaching them how to communicate is one of the most underrated parts "
                    "of being a coach.",
                ],
                "prompt": (
                    "I am helping [player name] communicate with college coaches.\n"
                    "They are a [grade] [position] with [skills or stats].\n"
                    "\n"
                    "Help me coach them on:\n"
                    "\n"
                    "INITIAL EMAIL: Subject line, who they are, value proposition, film links,\n"
                    "call to action\n"
                    "FOLLOW-UP STRATEGY: When, what to say, how often is too often\n"
                    "SOCIAL MEDIA: What coaches look for, what to post vs. avoid\n"
                    "CAMP OR VISIT COMMUNICATION: Introductions, questions to ask, thank you\n"
                    "notes\n"
                    "KEEPING COACHES UPDATED: Season updates, academics, awards, schedule\n"
                    "\n"
                    "Player details: [level, realistic options, strengths, academics, personality]"
                ),
                "good": (
                    "Drafted email templates the player can send, with specific subject lines, "
                    "opening lines, and clear next steps. The output should match the level the "
                    "player is realistically targeting."
                ),
                "iterate": [
                    ("If templates feel generic",
                     "Make the email more specific to my player. Reference their actual stats and position."),
                    ("If the level is wrong",
                     "Adjust this for a player targeting D3 and JUCO programs, not high D1."),
                    ("If you want a follow-up",
                     "Now write the second email I send if I don't hear back in 2 weeks."),
                ],
                "tip": "Have the player draft their own version after seeing the AI's example. "
                       "Compare them side by side. The point is for them to learn how to write "
                       "these emails, not to send AI-generated ones forever.",
            },
        ],
    },
    {
        "numeral": "V",
        "title": "GAME PREPARATION AND SCOUTING",
        "tagline": "Outprepare every opponent with systematic game planning",
        "prompts": [
            {
                "id": "scouting-report",
                "title": "Opponent Scouting Report Builder",
                "use_case": "Prepare your team with a clear, actionable game plan.",
                "why": [
                    "A good scouting report tells your players three things: what the opponent "
                    "does, what we need to stop, and what we're going to attack. Most coaches "
                    "over-pack their reports with information players can't remember during the "
                    "game. Less is more.",
                ],
                "prompt": (
                    "I am preparing to play [opponent] on [date].\n"
                    "Help me create a clear, actionable scouting report.\n"
                    "\n"
                    "OPPONENT OVERVIEW: Record, offensive style, defensive style, best players\n"
                    "THEIR STRENGTHS: What they do well, what makes them dangerous\n"
                    "THEIR WEAKNESSES: What they struggle with, how others have beaten them\n"
                    "KEYS TO THE GAME: 3-5 things we MUST do to win\n"
                    "DEFENSIVE GAME PLAN: How we guard their best players, what sets to stop\n"
                    "OFFENSIVE GAME PLAN: What we attack, which of our actions work best\n"
                    "PERSONNEL MATCHUPS: Who guards whom? Where are the advantages?\n"
                    "PRACTICE PREPARATION: What to work on, how to simulate their style\n"
                    "\n"
                    "What I know about opponent: [film notes, past games, intel]"
                ),
                "good": (
                    "A scouting report that fits on one to two pages. The keys to the game should "
                    "be 3 to 5, not 10. Players can hold three things in their heads on game day, "
                    "not 30."
                ),
                "iterate": [
                    ("If the report is too long",
                     "Cut this in half. Keep only what players will actually remember during the game."),
                    ("If you want a player version",
                     "Now give me a one-page version I can hand to my players."),
                    ("If you need bench reminders",
                     "Now give me the bench reminders I should yell during the game. Short phrases only."),
                ],
                "tip": "Print two versions: a long one for you and your assistants, and a "
                       "one-page version with just the keys for the players. They don't need the "
                       "same level of detail you do.",
            },
            {
                "id": "game-day-checklist",
                "title": "Game Day Preparation Checklist",
                "use_case": "Stay organized and focused on game day.",
                "why": [
                    "Game days are full of small details that derail you if you forget them. A "
                    "checklist isn't weakness, it's discipline. The best head coaches run from a "
                    "list because their brain needs to be free for the game.",
                ],
                "prompt": (
                    "Create a comprehensive game day checklist for me.\n"
                    "\n"
                    "PRE-GAME (Morning): Review scouting report, 3 keys, pre-game talk,\n"
                    "confirm transportation, check roster and eligibility\n"
                    "\n"
                    "ARRIVAL (90 min before): Walk court, coordinate officials, set up bench\n"
                    "\n"
                    "TEAM ARRIVAL (60 min before): Uniforms ready, team meeting, warm-up,\n"
                    "individual shooting, final pre-game meeting\n"
                    "\n"
                    "DURING GAME: Rotation plan, timeout script, halftime adjustments,\n"
                    "assistant communication, bench management\n"
                    "\n"
                    "POST-GAME: Brief team talk, opponent interaction, equipment, schedule next\n"
                    "\n"
                    "THAT NIGHT: Review film, notes for practice, decompress\n"
                    "\n"
                    "Customize for: [Home vs. away, level of program]"
                ),
                "good": (
                    "A checklist you can actually print and check off. Each item should be specific."
                ),
                "iterate": [
                    ("If you want it shorter",
                     "Trim this to the most important 10 items."),
                    ("If you want it for road games",
                     "Now adjust this checklist for an away game. What changes?"),
                    ("If you want assistant assignments",
                     "Now show me which items I delegate to my assistants and which I keep myself."),
                ],
                "tip": "Use the same checklist every game. The repetition is the point. By the "
                       "third game, you'll have it memorized.",
            },
            {
                "id": "timeout-framework",
                "title": "Timeout Strategy Framework",
                "use_case": "Maximize the impact of your 60-second timeouts.",
                "why": [
                    "Most timeouts are wasted. Coaches use them to vent, players check their "
                    "water, and 60 seconds evaporate. Sixty seconds is enough time to change the "
                    "game if you know what you're doing with it.",
                ],
                "prompt": (
                    "Help me create a timeout framework so I am always intentional.\n"
                    "\n"
                    "TIMEOUT CATEGORIES:\n"
                    "Momentum Timeout: stopping opponent run, reset energy\n"
                    "Strategic Timeout: making adjustments, changing what is not working\n"
                    "End of Quarter or Half: maximizing possession, execution, clock management\n"
                    "Late Game: crunch time execution, trust, mental toughness\n"
                    "\n"
                    "TIMEOUT STRUCTURE (60 seconds):\n"
                    ":00-:10 Players hydrate, catch breath, get to huddle\n"
                    ":10-:30 Coach delivers main message (clear, concise)\n"
                    ":30-:50 Tactical adjustments\n"
                    ":50-:60 Final emphasis, energy boost, break\n"
                    "\n"
                    "KEYS: One main point. Be calm. Use player names. End with confidence.\n"
                    "Help me script common timeout situations in advance.\n"
                    "\n"
                    "My timeout tendencies: [what I usually do well or poorly]\n"
                    "Common game situations we face: [runs, late game, foul trouble, etc.]\n"
                    "My team personality: [do they respond to fire or calm? leaders who speak up?]"
                ),
                "good": (
                    "A framework with scripted language for the most common timeout situations. "
                    "You should get specific phrases like \"Down 6, two minutes left, we need a "
                    "stop and a quick basket.\""
                ),
                "iterate": [
                    ("If you want game-specific scripts",
                     "Now give me the exact timeout script for these 4 situations."),
                    ("If you talk too much",
                     "Make my talking shorter. Players check out after 15 seconds."),
                    ("If you want bench reminders",
                     "Give me the 3-word reminders I should yell from the bench between timeouts."),
                ],
                "tip": "Practice timeouts in scrimmages. Stop the action, call a timeout, run the "
                       "framework. By the time you're in a real game, the structure is muscle "
                       "memory.",
            },
        ],
    },
    {
        "numeral": "VI",
        "title": "HALFTIME AND POST-GAME",
        "tagline": "Make every break count and respond with intention",
        "prompts": [
            {
                "id": "halftime",
                "title": "Halftime Speech and Adjustment Framework",
                "use_case": "Maximize your 10 to 15 minutes at halftime.",
                "why": [
                    "Halftime is the most misused 15 minutes in basketball. Coaches walk in hot, "
                    "talk for 12 minutes, and send players out confused. The best halftimes have "
                    "a clear structure: settle, identify, adjust, motivate.",
                ],
                "prompt": (
                    "Help me structure halftime effectively for any situation.\n"
                    "\n"
                    "HALFTIME STRUCTURE (15 minutes):\n"
                    "Minutes 1-3: Initial break, water, settle in (do not ambush players)\n"
                    "Minutes 4-8: Film or stats - what is working, what is hurting us\n"
                    "Minutes 9-12: Adjustments - defensive changes, offensive changes, matchups\n"
                    "Minutes 13-15: Motivation and send-off\n"
                    "\n"
                    "SITUATIONAL MESSAGES:\n"
                    "If Winning: They will make a run. Here is how we respond. Stay aggressive.\n"
                    "If Losing: We are right here. Win the first 4 minutes of this half.\n"
                    "If Close: This is what we work for. We are built for this.\n"
                    "\n"
                    "PITFALLS: Talking too long, too many adjustments, killing confidence\n"
                    "\n"
                    "My halftime tendencies: [Do I talk too long? Get too emotional?]\n"
                    "Our team right now: [where we are, recent results, morale]\n"
                    "My biggest halftime challenge: [staying calm, prioritizing, motivating]"
                ),
                "good": (
                    "A minute-by-minute halftime structure with specific scripts for winning, "
                    "losing, and close games. The output should give you words for the hard "
                    "moments, not just frameworks."
                ),
                "iterate": [
                    ("If you want to limit adjustments",
                     "Force me to pick only 1 offensive adjustment and 1 defensive adjustment."),
                    ("If you want a calm-down version",
                     "Give me a halftime structure for when I'm angry and need to slow myself down."),
                    ("If you want a quick reset",
                     "Now give me a 90-second halftime version for when the team is unraveling."),
                ],
                "tip": "Spend the first 3 minutes saying nothing. Let players hydrate. The worst "
                       "halftime mistakes happen in minute 1 when emotion is still running the "
                       "show.",
            },
            {
                "id": "post-game",
                "title": "Post-Game Immediate Response Framework",
                "use_case": "What to say right after the game.",
                "why": [
                    "Post-game is when coaches do the most damage. Win, you go too soft. Lose, "
                    "you go too hard. Either way, you say things you regret.",
                ],
                "prompt": (
                    "Help me prepare post-game responses so I am intentional, not emotional.\n"
                    "\n"
                    "SCENARIO 1 - CONVINCING WIN:\n"
                    "Acknowledge performance, credit preparation, perspective, avoid complacency\n"
                    "\n"
                    "SCENARIO 2 - CLOSE WIN:\n"
                    "Acknowledge adversity, credit winning plays, learning opportunities\n"
                    "\n"
                    "SCENARIO 3 - CLOSE LOSS (heartbreaker):\n"
                    "Acknowledge hurt, credit effort, perspective and growth, resilience message\n"
                    "\n"
                    "SCENARIO 4 - BAD LOSS:\n"
                    "Honest but brief. We will talk more tomorrow. Everyone shares responsibility.\n"
                    "\n"
                    "PRINCIPLES: Keep it brief (2-5 min), read the room, model composure,\n"
                    "always end with support, even when disappointed\n"
                    "\n"
                    "My emotional triggers after games: [what makes me say things I regret]\n"
                    "My team this season: [maturity level, how they handle adversity]\n"
                    "A past post-game moment I wish I handled differently: [describe if\n"
                    "applicable]"
                ),
                "good": (
                    "Four short scripts (2 to 5 minutes each) you could deliver in the locker "
                    "room. The bad loss script should be the shortest."
                ),
                "iterate": [
                    ("If a script is too long",
                     "Cut this to 2 minutes max. After a tough game, players don't hear past minute 3."),
                    ("If you want a calmer voice",
                     "Rewrite this in a calmer tone. I tend to be too fired up post-game."),
                    ("If you want to delay tough talk",
                     "Now give me what I should say IN the locker room versus what I save for the next day."),
                ],
                "tip": "After a bad loss: short, honest, end with support, save the real "
                       "conversation for tomorrow. Most of what you say after a bad loss gets "
                       "remembered as anger, not lessons.",
            },
            {
                "id": "film-review",
                "title": "Film Review Session Framework",
                "use_case": "Make film sessions productive, not just critical.",
                "why": [
                    "Most film sessions are coaches yelling at clips while players check out. A "
                    "good film session balances praise with critique, asks more than it tells, "
                    "and ends with energy.",
                ],
                "prompt": (
                    "Help me structure film review sessions that improve without destroying\n"
                    "confidence.\n"
                    "\n"
                    "STRUCTURE:\n"
                    "Opening (5 min): Set tone, identify focus areas\n"
                    "What We Did Well (10-15 min): 5-7 good clips, spread praise, explain WHY\n"
                    "Areas to Improve (15-20 min): Show breakdowns, explain WHY not just WHO,\n"
                    "ask players what they see, show the correct way after the mistake\n"
                    "Finish Strong (5-10 min): Winning plays, connect to next opponent\n"
                    "\n"
                    "RULES: Use specific examples, show same player doing it wrong then right,\n"
                    "ask questions, do not embarrass publicly, do not dwell without solutions\n"
                    "\n"
                    "INDIVIDUAL FILM: When 1-on-1 is better, critiquing without destroying\n"
                    "confidence\n"
                    "\n"
                    "My team context: [age group, attention span, how they respond to film]\n"
                    "Our film setup: [Hudl? projector? How much film access?]\n"
                    "Players who need individual film sessions: [names, why, what to address]"
                ),
                "good": (
                    "A session structure with specific time blocks and talking points. The output "
                    "should include discussion questions to use with players (not just things to "
                    "tell them)."
                ),
                "iterate": [
                    ("If it's too long",
                     "Cut the session to 30 minutes. Players won't focus longer than that."),
                    ("If you want more questions",
                     "Replace half of my talking with questions to the players."),
                    ("If you want individual film",
                     "Now give me a structure for a 15-minute one-on-one film session."),
                ],
                "tip": "End every film session with a winning play. Always. Even after a bad "
                       "loss. The last thing they see should be evidence that they can do this. "
                       "Memory is shaped by endings.",
            },
        ],
    },
    {
        "numeral": "VII",
        "title": "OFF-SEASON PROGRAM BUILDING",
        "tagline": "Championship teams are built between seasons",
        "prompts": [
            {
                "id": "off-season-plan",
                "title": "Off-Season Development Plan",
                "use_case": "Structure a productive off-season for growth.",
                "why": [
                    "Championship teams aren't built in November. They're built in May, June, and "
                    "July. If you don't plan it, the off-season disappears.",
                ],
                "prompt": (
                    "Help me create a comprehensive off-season plan.\n"
                    "\n"
                    "PHASE 1 - POST-SEASON BREAK (2-4 weeks): Rest, recovery, season evaluation\n"
                    "PHASE 2 - SPRING (April-May): Skill workouts 2-3x/week, strength program,\n"
                    "open gym (player-led), team bonding, leadership development\n"
                    "PHASE 3 - SUMMER (June-July): Team workouts 3-4x/week, summer league,\n"
                    "strength training, speed and agility, nutrition, college exposure events\n"
                    "PHASE 4 - PRE-SEASON PREP (August): Increased intensity, chemistry,\n"
                    "system installation, leadership structure, role clarity\n"
                    "\n"
                    "MEASURING PROGRESS: Pre and post testing, skill assessments, leadership\n"
                    "growth\n"
                    "\n"
                    "My program resources: [gym access, weight room, budget, trainer availability]\n"
                    "Number of returning players: [how many, what positions, who are future\n"
                    "leaders]\n"
                    "Biggest off-season priorities: [what we need most based on last season]\n"
                    "Realistic commitment level: [how often can players realistically show up?]"
                ),
                "good": (
                    "A four-phase plan with weekly schedules, measurable goals, and clear "
                    "priorities. The plan should match your actual resources, not an idealized "
                    "version."
                ),
                "iterate": [
                    ("If it's too aggressive",
                     "Adjust this for players who realistically show up twice a week, not five."),
                    ("If you want a player handout",
                     "Now give me a one-page summary I can hand to each player."),
                    ("If you need parent communication",
                     "Now write a short email to parents explaining the plan."),
                ],
                "tip": "Cancel anything in the plan that fewer than 50% of your players will show "
                       "up to. An empty open gym is worse than no open gym. Plan for the team you "
                       "have, not the team you wish you had.",
            },
            {
                "id": "summer-strategy",
                "title": "Summer Camp and Exposure Strategy",
                "use_case": "Help players maximize summer basketball.",
                "why": [
                    "Summer is when families spend a lot of money on the wrong things. Bad camps. "
                    "Wrong AAU teams. Burnout. Your job is to help them make smart choices.",
                ],
                "prompt": (
                    "Help me guide players and families on summer basketball.\n"
                    "\n"
                    "CAMP TYPES:\n"
                    "Team Camps: bonding, competition (1-2 per summer)\n"
                    "Skill Development Camps: individual improvement (1-2 per summer)\n"
                    "College Showcase Camps: recruiting exposure (2-4 for serious prospects)\n"
                    "\n"
                    "AAU GUIDANCE: Choose the program carefully. Quality over quantity.\n"
                    "Do not sacrifice high school relationships.\n"
                    "\n"
                    "BUILDING RECRUITING PROFILE: Highlight film, recruiting profile,\n"
                    "camps at target schools, coach communication\n"
                    "\n"
                    "FAMILY COMMUNICATION: Realistic assessment, cost vs. benefit, avoiding\n"
                    "burnout\n"
                    "\n"
                    "Players with college potential: [names, grades, realistic level]\n"
                    "AAU situation in our area: [which programs, quality, relationship with them]\n"
                    "Budget reality for our families: [Can most afford camps? need scholarships?]\n"
                    "My biggest concern about summer basketball: [burnout, bad coaching, loyalty,\n"
                    "etc.]"
                ),
                "good": (
                    "A guide that gives families a clear framework for deciding which camps to "
                    "attend, which AAU programs to consider, and how to balance basketball with "
                    "rest."
                ),
                "iterate": [
                    ("If it's too generic",
                     "Make this specific to a [grade] [position] who is realistically a [D2/D3/JUCO/walk-on] level player."),
                    ("If you want a parent version",
                     "Now write this as a one-page letter I can email to parents in March."),
                    ("If you want talking points",
                     "Give me 5 questions a family should ask before signing up for any summer camp."),
                ],
                "tip": "Have one direct summer conversation with each family by mid-March. The "
                       "good decisions get made in February. By April, families have already "
                       "committed to things they'll regret.",
            },
        ],
    },
    {
        "numeral": "VIII",
        "title": "TEAM BUILDING AND LEADERSHIP",
        "tagline": "Build genuine connections and develop leaders who drive culture",
        "prompts": [
            {
                "id": "team-bonding",
                "title": "Team Bonding Activities Library",
                "use_case": "Build genuine relationships beyond basketball.",
                "why": [
                    "Bonding doesn't happen in pre-game huddles. It happens in small moments off "
                    "the court. Teams that genuinely like each other defend harder, share the "
                    "ball more, and stay together in tough games. Bonding is competitive "
                    "advantage.",
                ],
                "prompt": (
                    "Help me create team bonding activities that actually work.\n"
                    "\n"
                    "EARLY SEASON: Team dinners, escape rooms, community service, scavenger\n"
                    "hunts\n"
                    "IN-SEASON: Post-game meals, film nights, team breakfast, video game\n"
                    "tournaments\n"
                    "LEADERSHIP: Book study, observe other teams, plan activities, mentor\n"
                    "younger players\n"
                    "ADVERSITY: Tough workouts with reward, open conversation circles, guest\n"
                    "speakers\n"
                    "\n"
                    "QUESTIONS FOR DEEPER CONNECTION:\n"
                    "What is one thing people do not know about you?\n"
                    "Who had the biggest impact on your basketball journey?\n"
                    "What do you need from your teammates to be your best?\n"
                    "\n"
                    "PITFALLS: Do not force it, respect introverts, make it inclusive\n"
                    "\n"
                    "My team personality: [loud or quiet, tight-knit or cliques]\n"
                    "Team size and makeup: [how many players, grade breakdown]\n"
                    "Past bonding that worked: [anything that clicked before]\n"
                    "Past bonding that flopped: [what felt forced or fell flat]"
                ),
                "good": (
                    "A list of activities with notes on which fit your team's personality, when "
                    "in the season to use them, and which to skip."
                ),
                "iterate": [
                    ("If activities feel generic",
                     "Filter these for a quiet team that doesn't love forced bonding."),
                    ("If you want a season calendar",
                     "Now lay out one bonding activity per month from October to March."),
                    ("If you need budget options",
                     "Filter this for activities that cost under $5 per player or are free."),
                ],
                "tip": "The best bonding moment of the year is usually unplanned. Your job isn't "
                       "to create magic. It's to create the conditions where magic can happen. "
                       "Schedule the time. Let the team write the rest.",
            },
            {
                "id": "captains",
                "title": "Captain and Leadership Structure Development",
                "use_case": "Empower player leaders to drive culture.",
                "why": [
                    "If you're the only voice holding standards, your team will only meet "
                    "standards when you're watching. Most coaches name captains. Few actually "
                    "develop them.",
                ],
                "prompt": (
                    "Help me develop a leadership structure that empowers players to lead.\n"
                    "\n"
                    "SELECTING CAPTAINS: Coach selection vs. team vote vs. combination?\n"
                    "Criteria: character, work ethic, communication, accountability, respect\n"
                    "\n"
                    "RESPONSIBILITIES:\n"
                    "Before Practice: Arrive early, set tone, check in with teammates\n"
                    "During Practice: Model effort, vocal leadership, hold accountable\n"
                    "During Games: Bench energy, communication, respond to adversity first\n"
                    "Off-Court: Academic standard-bearer, plan activities, address conflicts\n"
                    "\n"
                    "CAPTAIN DEVELOPMENT: Regular meetings, leadership training, scenario\n"
                    "practice\n"
                    "\n"
                    "LEADERSHIP TIERS:\n"
                    "Captains (2-3): Overall leadership, coach collaboration\n"
                    "Leadership Council (5-7): Support captains, class representatives\n"
                    "\n"
                    "My current captain candidates: [names, strengths, concerns about each]\n"
                    "Past leadership issues: [Have captains struggled before? How?]\n"
                    "My team dynamic: [Who do players naturally follow?]\n"
                    "My leadership style as a coach: [hands-on, empower players, mix of both]"
                ),
                "good": (
                    "A clear leadership structure with selection criteria, defined "
                    "responsibilities, and a development plan. The output should include "
                    "scenarios to practice with captains."
                ),
                "iterate": [
                    ("If you want captain training",
                     "Now give me 5 scenarios I can role-play with my captains so they're ready before the season."),
                    ("If you want a captain meeting agenda",
                     "Create an agenda for a 30-minute weekly captains' meeting."),
                    ("If selection is hard",
                     "Help me choose between [two players] for captain. Walk through the trade-offs."),
                ],
                "tip": "Meet with your captains weekly. Not about basketball. About leadership. "
                       "The 20 minutes you spend developing them is the highest-leverage time of "
                       "the season.",
            },
        ],
    },
    {
        "numeral": "IX",
        "title": "MENTAL TRAINING AND SPORTS PSYCHOLOGY",
        "tagline": "The mental game separates good teams from great ones",
        "prompts": [
            {
                "id": "pre-game-mental",
                "title": "Pre-Game Mental Preparation Routine",
                "use_case": "Help players arrive mentally ready to compete.",
                "why": [
                    "Most players show up to games with their bodies warm and their minds "
                    "scattered. The mental game decides close games, and most teams never train "
                    "it.",
                ],
                "prompt": (
                    "Help me teach my players a pre-game mental preparation routine.\n"
                    "\n"
                    "ROUTINE (60-90 min before tip):\n"
                    "Step 1 - Arrival: Personal zone-in time, physical preparation\n"
                    "Step 2 - Team Warm-Up: Physical readiness + team connection\n"
                    "Step 3 - Individual Prep: Shooting routine, visualization, self-talk\n"
                    "Step 4 - Pre-Game Meeting: Keys, tactical reminders, motivation\n"
                    "Step 5 - Tip-Off Ready: Loose, warm, focused, confident, aggressive\n"
                    "\n"
                    "MENTAL SKILLS TO TEACH:\n"
                    "Visualization: See yourself making the play before you do it\n"
                    "Self-Talk: Trust my shot, Make the read, I am ready for this\n"
                    "Breathing: Deep breath routines, free throw rituals\n"
                    "Focus Control: Control effort and attitude, let go of refs and outcome\n"
                    "\n"
                    "DIFFERENT PLAYER NEEDS: Too amped (calming), too relaxed (intensity),\n"
                    "nervous (confidence)\n"
                    "\n"
                    "My team age and maturity level: [freshman, varsity, mix]\n"
                    "Players who get too nervous before games: [names, what you have noticed]\n"
                    "Players who do not take pre-game seriously enough: [names]\n"
                    "Current pre-game routine: [what we do now, what is working]"
                ),
                "good": (
                    "A 60 to 90 minute routine your players can execute, with guidance for "
                    "different personality types (nervous kids vs. kids who don't take it "
                    "seriously)."
                ),
                "iterate": [
                    ("If you want a player handout",
                     "Now give me a one-page handout I can give players to follow on game day."),
                    ("If routines vary by player",
                     "Create separate versions for nervous players vs. players who need to get amped up."),
                    ("If you want simpler",
                     "Strip this down to 5 simple things every player should do in the 30 minutes before tip."),
                ],
                "tip": "Teach the routine in pre-season practices. By the time the regular "
                       "season starts, it's automatic. Game day shouldn't be the first time "
                       "players try to visualize.",
            },
            {
                "id": "mental-toughness",
                "title": "In-Game Mental Toughness Development",
                "use_case": "Help players respond to adversity during games.",
                "why": [
                    "Adversity is the rule, not the exception. Mentally tough players don't "
                    "avoid these moments. They have a trained response. Mental toughness isn't "
                    "about being unfeeling. It's about being unshakeable.",
                ],
                "prompt": (
                    "Help me teach my players mental toughness during games.\n"
                    "\n"
                    "ADVERSITY SCENARIOS:\n"
                    "Player Makes Mistake: Quick acknowledgment, immediate reset, next play\n"
                    "Bad Call by Official: Quick reaction OK, immediate refocus, channel into\n"
                    "defense\n"
                    "Opponent Goes on Run: Next possession mentality, trust system, controlled\n"
                    "urgency\n"
                    "Late Game Pressure: Embrace the moment, aggressive confidence, trust\n"
                    "preparation\n"
                    "\n"
                    "MENTAL TOUGHNESS MANTRAS:\n"
                    "Next play (most important phrase in basketball)\n"
                    "Trust my work / I belong here / Pressure is a privilege\n"
                    "\n"
                    "BUILDING IN PRACTICE: Down 5 with 2 min drills, consecutive free throws,\n"
                    "fatigue + execution drills, high stakes scrimmages\n"
                    "\n"
                    "INDIVIDUAL DIFFERENCES: Competitive (channel fire), even-keeled\n"
                    "(find triggers), emotionally fragile (small wins, extra encouragement)\n"
                    "\n"
                    "Our biggest mental toughness challenge this season: [what breaks us down]\n"
                    "Players who struggle most with adversity: [names, patterns]\n"
                    "Players who are mentally tough (model for others): [names, what they do\n"
                    "well]\n"
                    "Pressure situations where we have crumbled before: [specific examples]"
                ),
                "good": (
                    "A practical guide with specific drills, scripts, and mantras. The best "
                    "output gives you things you can implement in tomorrow's practice, not just "
                    "concepts."
                ),
                "iterate": [
                    ("If you want practice drills",
                     "Now give me 5 specific drills I can run in practice that build mental toughness under pressure."),
                    ("If you want player-specific",
                     "Now create a plan for [player] who tends to crumble after one mistake."),
                    ("If you want a team mantra",
                     "Help me pick one mantra my team will say after every mistake."),
                ],
                "tip": "Pick one mental toughness phrase as a team mantra. Just one. Say it "
                       "after every mistake in practice. Repetition builds the habit. Variety "
                       "kills it.",
            },
        ],
    },
    {
        "numeral": "X",
        "title": "MEDIA AND SOCIAL MEDIA",
        "tagline": "Build your brand and manage public presence intentionally",
        "prompts": [
            {
                "id": "social-media",
                "title": "Social Media and Program Brand Strategy",
                "use_case": "Build your brand without creating liability.",
                "why": [
                    "Your program has a brand whether you manage it or not. Smart programs "
                    "control their narrative. Sloppy ones become the post-game tweet that goes "
                    "viral.",
                ],
                "prompt": (
                    "I want to use social media to build our program brand.\n"
                    "\n"
                    "PLATFORM STRATEGY: Which platforms, the purpose of each, and who manages\n"
                    "them\n"
                    "\n"
                    "CONTENT PILLARS: Player spotlights, behind-the-scenes, game recaps,\n"
                    "community service, alumni features, recruiting exposure\n"
                    "\n"
                    "WHAT WE NEVER POST: Negative comments, embarrassing comparisons,\n"
                    "out-of-context content, post-loss venting\n"
                    "\n"
                    "PLAYER GUIDELINES: The grandmother test, college coaches are watching,\n"
                    "consequences, positive ways to build a personal brand\n"
                    "\n"
                    "HANDLING NEGATIVE ATTENTION: When to respond vs. ignore, protect players\n"
                    "\n"
                    "POST-GAME MEDIA: Interview handling, template answers for wins and losses\n"
                    "\n"
                    "Program context: [size, community interest, current presence, goals]"
                ),
                "good": (
                    "A strategy that includes a clear posting cadence, specific content ideas, "
                    "and rules for what never gets posted. The output should also cover crisis "
                    "response."
                ),
                "iterate": [
                    ("If you want a content calendar",
                     "Now lay out a sample 4-week content calendar with specific post ideas."),
                    ("If you need crisis response",
                     "Now give me a step-by-step plan for what to do if a player posts something controversial."),
                    ("If you want to delegate",
                     "Now create a one-page guide I can give to a parent volunteer who manages our social media."),
                ],
                "tip": "Pick one platform and do it well rather than being mediocre on five. For "
                       "most programs, that's Instagram. Twitter and TikTok are bonuses, not "
                       "requirements.",
            },
            {
                "id": "media-skills",
                "title": "Teaching Players Media and Interview Skills",
                "use_case": "Prepare players to represent themselves and the program.",
                "why": [
                    "Most high school players have never been interviewed. The first time a "
                    "microphone goes in their face, they freeze, ramble, or say something they "
                    "regret. Five minutes of preparation prevents a lot of cringe.",
                ],
                "prompt": (
                    "Help me teach my players interview and public representation skills.\n"
                    "\n"
                    "INTERVIEW BASICS: Eye contact, speak clearly, credit teammates first,\n"
                    "be humble in victory, gracious in defeat, keep answers short\n"
                    "\n"
                    "TEMPLATE ANSWERS:\n"
                    "After Win: Our team played well. We prepared and executed our game plan.\n"
                    "After Loss: Credit to opponent. We will learn and get back to work.\n"
                    "\n"
                    "WHAT TO AVOID: Calling out teammates or coaches, complaining about refs,\n"
                    "guaranteeing wins, oversharing personal information\n"
                    "\n"
                    "SOCIAL MEDIA FOR RECRUITS: Your timeline is your resume,\n"
                    "post highlights, training, academics, engage positively with programs\n"
                    "\n"
                    "Player context: [which players need this, maturity level, media interest]"
                ),
                "good": (
                    "A short training session you could run in 20 minutes with template answers, "
                    "practice scenarios, and rules to follow."
                ),
                "iterate": [
                    ("If you want practice scenarios",
                     "Give me 5 mock interview questions I can ask my players to practice."),
                    ("If you need it for a specific player",
                     "Now create a quick guide for [player] who tends to overshare in interviews."),
                    ("If you want recruit-specific",
                     "Now adjust this for a player who's getting recruited and might be on camera at college visits."),
                ],
                "tip": "Roleplay interviews in pre-season. You play the reporter. Hit them with "
                       "the awkward questions. The first time a real reporter asks shouldn't be "
                       "the first time they hear it.",
            },
        ],
    },
    {
        "numeral": "XI",
        "title": "DIFFICULT PERSONALITIES",
        "tagline": "Strategies for the players and parents who test your patience",
        "prompts": [
            {
                "id": "difficult-player",
                "title": "Difficult Player Personality Playbook",
                "use_case": "Strategies for coaching challenging attitudes.",
                "why": [
                    "Every roster has them. The talented kid who won't commit. The negative "
                    "voice. The kid whose parents have ruined them. This playbook gives you "
                    "specific strategies for the personalities you'll see every year.",
                ],
                "prompt": (
                    "Help me develop strategies for coaching difficult player personalities.\n"
                    "\n"
                    "PERSONALITY TYPES TO ADDRESS:\n"
                    "The Talented But Uncommitted: Incredible ability, inconsistent effort\n"
                    "The Negative or Toxic Influence: Complains, eye-rolls, poisons attitudes\n"
                    "The Parent-Influenced Player: Repeats parent complaints, entitled\n"
                    "The Low-Confidence Player: Afraid of mistakes, shrinks in big moments\n"
                    "The Ball-Hog or Selfish Player: Over-dribbles, forces bad shots\n"
                    "The Team-First Kid Who Does Not Play Much: Great attitude, limited skill\n"
                    "\n"
                    "For each type, I need:\n"
                    "- Signs and symptoms to recognize\n"
                    "- Strategy for reaching them\n"
                    "- What does NOT work\n"
                    "\n"
                    "UNIVERSAL PRINCIPLES: Every player needs to feel seen, heard, and valued.\n"
                    "Relationships first, correction second. Consistent standards, flexible\n"
                    "approach.\n"
                    "\n"
                    "Help me assess: [Describe specific players and behaviors]"
                ),
                "good": (
                    "Specific strategies for each personality type with what works and what "
                    "backfires. The output should be willing to tell you when a player needs to "
                    "be cut or benched, not just managed."
                ),
                "iterate": [
                    ("If it's too soft",
                     "Be honest. Some players need to be cut or benched. Tell me when that's the right call."),
                    ("If you want help with a specific player",
                     "Now apply this to my player [name] who [behavior]. What do I do this week?"),
                    ("If you want a quick reference",
                     "Now give me a one-page cheat sheet with the type, top sign, and the move that works."),
                ],
                "tip": "The talented but uncommitted player is the most addictive coaching "
                       "project. Set a time limit. If they haven't shifted by [date], stop "
                       "bending the program around them. One player isn't worth losing the team.",
            },
            {
                "id": "difficult-parent",
                "title": "Difficult Parent Management Playbook",
                "use_case": "Navigate the most common parent situations.",
                "why": [
                    "Coaching kids is the easy part. Coaching their parents is what makes you "
                    "old. Once you recognize the pattern, you can respond from a script instead "
                    "of reacting from emotion.",
                ],
                "prompt": (
                    "Help me develop strategies for handling difficult parent situations.\n"
                    "\n"
                    "PARENT TYPES:\n"
                    "Playing-Time Complainer: Empathize, redirect to development, give\n"
                    "benchmarks\n"
                    "Sideline Coach: Set expectations early, private conversation if it\n"
                    "continues\n"
                    "Conspiracy Theorist: Stay factual, invite to watch practice, document\n"
                    "Helicopter or Over-Involved: Set boundaries, empower the player to\n"
                    "communicate\n"
                    "The Advocate (Helpful): Engage them, give roles, thank publicly\n"
                    "\n"
                    "CRISIS SITUATIONS:\n"
                    "Parent threatens administration: Stay calm, document, involve AD\n"
                    "proactively\n"
                    "Parent confronts you after game: Schedule time tomorrow. Walk away if\n"
                    "needed.\n"
                    "Parent tries to get you fired: Document, communicate with admin, build\n"
                    "allies.\n"
                    "\n"
                    "COMMUNICATION TEMPLATES:\n"
                    "Response to playing time email\n"
                    "Response to angry post-game email\n"
                    "\n"
                    "Help me prepare for: [Describe specific parent situations]"
                ),
                "good": (
                    "Specific strategies for each parent type plus drafted email templates for "
                    "the most common messages. The templates should sound like a coach, not a "
                    "lawyer."
                ),
                "iterate": [
                    ("If templates are too cold",
                     "Rewrite these to sound human. Firm, but warm. Like a coach who cares about the kid."),
                    ("If you want a specific email",
                     "Now help me draft a response to this exact parent email: [paste it]."),
                    ("If you need crisis prep",
                     "Walk me through what to do in the first 24 hours if a parent files a formal complaint with my AD."),
                ],
                "tip": "Document every parent interaction that has any tension in it. Date, what "
                       "was said, what you said. Email yourself a recap. When the parent "
                       "escalates (and they will), the documentation protects you with "
                       "administration.",
            },
            {
                "id": "injury-response",
                "title": "Injury Response and Return-to-Play Communication",
                "new_in_v3": True,
                "use_case": "Handle the injury moment, the family conversation, and the comeback without overstepping.",
                "why": [
                    "An injury tests everything at once: your composure in the moment, your "
                    "communication with a scared family, and your patience during the return. "
                    "Coaches get in trouble by playing doctor, going quiet, or rushing a kid "
                    "back. Your job isn't medical. It's communication, coordination, and keeping "
                    "the injured player connected to the team.",
                ],
                "prompt": (
                    "Help me build a plan for handling player injuries, from the moment it\n"
                    "happens through return to play.\n"
                    "\n"
                    "THE MOMENT: What I do on the court, what I say to the team, who calls\n"
                    "the parents and what we say (facts only, no diagnosis, next steps)\n"
                    "\n"
                    "THE FIRST 48 HOURS: Check-in message to the player, communication with\n"
                    "parents and the athletic trainer, what I tell the team, what I post or\n"
                    "do not post publicly\n"
                    "\n"
                    "DURING RECOVERY: Keeping the player involved (roles at practice and\n"
                    "games, film work, stat tracking), adjusting the rotation without\n"
                    "pretending nothing happened\n"
                    "\n"
                    "RETURN TO PLAY: Deferring completely to medical clearance, managing the\n"
                    "player who wants to rush back, managing the parent who is either pushing\n"
                    "or terrified, easing minutes back honestly\n"
                    "\n"
                    "BOUNDARIES: What is never my call as a coach. Phrases to avoid so I\n"
                    "never sound like I am practicing medicine or pressuring a return.\n"
                    "\n"
                    "My situation: [trainer access, past injury situations, current concerns]"
                ),
                "good": (
                    "A step-by-step communication plan with actual message drafts for the "
                    "parents and the team. The boundaries section should give you clean phrases "
                    "like \"That's a decision for the doctor and your family. My job is to have "
                    "your spot ready when you're cleared.\""
                ),
                "iterate": [
                    ("If a kid is hurt right now",
                     "Player [name] just [injury] yesterday. Draft tonight's message to the parents and what I tell the team tomorrow."),
                    ("If the parent is pushing an early return",
                     "Give me the exact words for a parent who wants their kid playing before clearance."),
                    ("If the player is struggling emotionally",
                     "Now give me a plan for keeping an injured senior engaged when the season is moving on without them."),
                ],
                "tip": "Text the injured kid on day 2, not just day 1. Everyone reaches out the "
                       "day it happens. Almost nobody follows up 48 hours later when the fear "
                       "and boredom actually set in. That second message is the one they "
                       "remember.",
            },
        ],
    },
    {
        "numeral": "XII",
        "title": "STAFF MANAGEMENT",
        "tagline": "Build a coaching staff that multiplies your impact",
        "prompts": [
            {
                "id": "staff-management",
                "title": "Building and Managing Your Coaching Staff",
                "use_case": "Get the most out of your assistant coaches.",
                "why": [
                    "A great staff multiplies you. A bad staff divides you. Most head coaches "
                    "under-invest in staff alignment because it feels like the easy part. It's "
                    "not.",
                ],
                "prompt": (
                    "Help me build and manage my coaching staff effectively.\n"
                    "\n"
                    "STAFF STRUCTURE: Define roles for Head Coach, Varsity Assistants,\n"
                    "JV Head Coach, Freshman Coach\n"
                    "\n"
                    "HIRING: Complementary skills, shared values, reliability, ego management\n"
                    "Red flags: Want own show, undermine decisions, cannot keep confidence\n"
                    "\n"
                    "STAFF MEETINGS:\n"
                    "Pre-season: Align philosophy, define roles, communication expectations\n"
                    "Weekly: Game review, practice planning, player updates, scouting\n"
                    "\n"
                    "DELEGATION: What to delegate (scouting, practice segments, film\n"
                    "breakdown)\n"
                    "What NOT to delegate (lineup, discipline, parent meetings about playing\n"
                    "time)\n"
                    "\n"
                    "DISAGREEMENTS: Debate behind closed doors, disagree and commit publicly\n"
                    "UNIFIED FRONT: Never disagree in front of players, same message at every\n"
                    "level\n"
                    "\n"
                    "My current staff: [names, roles, strengths, concerns about each]\n"
                    "Staff dynamic: [how long together, any tension, who works well together]\n"
                    "Biggest staff challenge right now: [communication, alignment, effort, ego]\n"
                    "What I need most from an assistant: [what gap am I trying to fill]"
                ),
                "good": (
                    "A staff management framework with specific role descriptions, meeting "
                    "agendas, and rules for staff communication. The best output doesn't avoid "
                    "the hard topics."
                ),
                "iterate": [
                    ("If you want meeting agendas",
                     "Now give me a sample agenda for our weekly 30-minute staff meeting."),
                    ("If you need to address an issue",
                     "Help me have a tough conversation with an assistant who [specific issue]."),
                    ("If you're hiring",
                     "Now give me 10 interview questions for a varsity assistant that reveal real character."),
                ],
                "tip": "The single best investment is a 30-minute weekly staff meeting you "
                       "protect like a game. Same time every week. The week you skip is the week "
                       "alignment starts cracking.",
            },
            {
                "id": "program-alignment",
                "title": "Program Alignment Across Levels",
                "use_case": "Create consistency from freshman to varsity.",
                "why": [
                    "If your freshman team runs different terminology than varsity, your players "
                    "spend three years unlearning what they were taught. The best varsity teams "
                    "in the country are good because the freshman team prepared them.",
                ],
                "prompt": (
                    "Help me align our program across all levels.\n"
                    "\n"
                    "SHARED: Same values, terminology, practice structure, behavioral standards\n"
                    "DIFFERS BY LEVEL: Complexity, playing time distribution, competitive\n"
                    "emphasis\n"
                    "\n"
                    "SYSTEM BY LEVEL:\n"
                    "Freshman: Fundamentals, basketball IQ, habits, love of the game\n"
                    "JV: Expanding skills, competition, preparing for varsity expectations\n"
                    "Varsity: Complete system, competing for championships, leadership\n"
                    "\n"
                    "STAFF ALIGNMENT: All-staff meetings, shared playbook, monthly cross-level\n"
                    "meetings\n"
                    "PLAYER MOVEMENT: Clear criteria, communication, trial period, return plan\n"
                    "DEVELOPMENT TRACKING: Skill assessments, physical testing, varsity\n"
                    "readiness checklist\n"
                    "\n"
                    "Help: [Number of levels, current alignment issues, staff dynamics]"
                ),
                "good": (
                    "A framework that shows what stays the same across levels and what evolves. "
                    "The output should include a varsity readiness checklist and clear criteria "
                    "for moving players up or down."
                ),
                "iterate": [
                    ("If you want a playbook spec",
                     "Now create the outline for a shared playbook all three levels would use."),
                    ("If you want a readiness checklist",
                     "Now make me a one-page varsity readiness checklist for evaluating JV players."),
                    ("If movement is fuzzy",
                     "Help me write the criteria for moving a player up mid-season and the conversation I have with the player and family."),
                ],
                "tip": "Hold one all-staff meeting per month. Every coach, every level. Same "
                       "room, same conversation. The teams that walk into varsity ready aren't "
                       "accidents. They were built three years earlier.",
            },
        ],
    },
    {
        "numeral": "XIII",
        "title": "ADDITIONAL COACHING TOOLS",
        "tagline": "Evaluate, adapt, and build something that lasts",
        "prompts": [
            {
                "id": "fundraising",
                "title": "Fundraising and Booster Club Playbook",
                "new_in_v3": True,
                "use_case": "Raise the money your program needs without letting money run your program.",
                "why": [
                    "Every program needs money, and money is where coaches get burned. A booster "
                    "club with no boundaries starts thinking donations buy playing time. A "
                    "fundraiser with sloppy accounting becomes a headline. The goal is simple: "
                    "raise what you need, document everything, and keep a bright line between "
                    "the checkbook and the lineup.",
                ],
                "prompt": (
                    "Help me build a fundraising plan and booster club structure for my\n"
                    "basketball program.\n"
                    "\n"
                    "THE NUMBER: Help me build a real budget first. Uniforms, travel,\n"
                    "tournament fees, equipment, camps. What does the season actually cost?\n"
                    "\n"
                    "FUNDRAISER MENU: Rank ideas by effort vs. return for my situation\n"
                    "(youth clinics run by players, shooting marathons, local business\n"
                    "sponsorships, game night events, online campaigns). Include who runs\n"
                    "each and a realistic dollar estimate.\n"
                    "\n"
                    "BOOSTER CLUB STRUCTURE: Roles, how money is handled and by whom\n"
                    "(never just one person, never just me), how spending gets approved,\n"
                    "and how everything gets reported to the school\n"
                    "\n"
                    "THE BRIGHT LINES: Donations never touch playing time or roster\n"
                    "decisions. How I say that out loud, early, and what I do the first\n"
                    "time a big donor's kid is unhappy about minutes.\n"
                    "\n"
                    "SPONSORSHIP PITCH: A short template for asking local businesses,\n"
                    "with what they get in return\n"
                    "\n"
                    "My situation: [school rules on fundraising, current booster setup,\n"
                    "annual budget gap, community size]"
                ),
                "good": (
                    "A season budget, a ranked fundraiser list matched to your community size, "
                    "and a booster structure with financial controls. The bright-lines section "
                    "should give you the exact sentence you say at the booster kickoff meeting."
                ),
                "iterate": [
                    ("If the ideas don't fit your town",
                     "We're a small rural school. Filter this for a community of [size] with [number] local businesses."),
                    ("If you need the pitch now",
                     "Write the one-page sponsorship letter for [business type] with three sponsorship tiers."),
                    ("If boosters are already a problem",
                     "A booster parent is [behavior]. Give me the conversation to reset boundaries without losing the support."),
                ],
                "tip": "Never let fundraising money pass through your personal account. Not "
                       "once, not overnight, not \"just to simplify.\" The coaches who lose "
                       "their jobs over money almost never stole anything. They just couldn't "
                       "prove they didn't.",
            },
            {
                "id": "season-evaluation",
                "title": "End-of-Season Program Evaluation",
                "use_case": "Honestly assess your season and build for next year.",
                "why": [
                    "Most coaches do informal end-of-season reviews and forget half of them by "
                    "July. A real evaluation is honest, written, and includes the things you'd "
                    "rather not look at.",
                ],
                "prompt": (
                    "Help me conduct a thorough end-of-season evaluation.\n"
                    "\n"
                    "TEAM REVIEW: Record vs. expectations, key games, improvement arc,\n"
                    "offensive assessment, defensive assessment\n"
                    "\n"
                    "PLAYER EVALUATIONS: Performance, growth, role fulfillment, attitude\n"
                    "grade, off-season priorities, projected role next season\n"
                    "\n"
                    "CULTURE ASSESSMENT: Did we live our values? Was leadership effective?\n"
                    "Did every player feel valued?\n"
                    "\n"
                    "COACHING SELF-EVALUATION: What I did well, where I fell short,\n"
                    "biggest mistakes, game management, relationships, staff management\n"
                    "\n"
                    "PLAYER EXIT INTERVIEWS:\n"
                    "What did you enjoy most? What was hardest?\n"
                    "What could I have done better as your coach?\n"
                    "\n"
                    "BUILDING FOR NEXT YEAR: Returning talent, roles to fill, top 5 priorities\n"
                    "\n"
                    "Reflect on: [biggest wins, biggest disappointments, what to change]"
                ),
                "good": (
                    "A multi-section evaluation you'd actually keep on file. The best output "
                    "forces you to be honest about coaching mistakes, not just team performance."
                ),
                "iterate": [
                    ("If self-evaluation is too easy",
                     "Be harder on me. What are 5 honest mistakes I likely made this season?"),
                    ("If you want exit interview questions",
                     "Now give me 10 questions for exit interviews to get real feedback, not polite answers."),
                    ("If you want a planning bridge",
                     "Based on this evaluation, give me a one-page plan for the first 4 weeks of off-season."),
                ],
                "tip": "Do exit interviews with every player, including seniors. Seniors will "
                       "tell you the truth because they're done. Returning players will tell you "
                       "what to fix. Both are gold.",
            },
            {
                "id": "crisis-playbook",
                "title": "Season Crisis Playbook",
                "use_case": "Navigate mid-season crises with composure.",
                "why": [
                    "A losing streak. A key injury. Chemistry breakdown. Crises are inevitable. "
                    "The teams that survive them have a coach who doesn't improvise in the "
                    "moment.",
                ],
                "prompt": (
                    "Help me prepare for and navigate crises during a season.\n"
                    "\n"
                    "LOSING STREAK (3+ losses): Acknowledge, simplify, back to basics,\n"
                    "create wins in practice, break streak mentality, individual check-ins\n"
                    "\n"
                    "KEY PLAYER INJURY: Support player first, opportunity for others,\n"
                    "adjust system, next-man-up, keep injured player involved\n"
                    "\n"
                    "CHEMISTRY BREAKDOWN: Team meeting, individual meetings, bonding off\n"
                    "court, revisit standards, address behaviors, make hard decisions if\n"
                    "needed\n"
                    "\n"
                    "EXTERNAL PRESSURE: Communicate with admin, document, do not engage\n"
                    "social media, lean on mentors, protect players from outside noise\n"
                    "\n"
                    "PERSONAL PLAYER ISSUES: Be human first, connect with school resources,\n"
                    "adjust expectations, maintain confidentiality, check in regularly\n"
                    "\n"
                    "PRINCIPLES: Stay calm, communicate more, simplify everything,\n"
                    "focus on effort and attitude, maintain perspective\n"
                    "\n"
                    "Help me prepare for: [current challenges or past crises]"
                ),
                "good": (
                    "A scenario-by-scenario playbook with specific moves for each crisis type. "
                    "The output should tell you what to do in the first 24 hours and what to do "
                    "over the next two weeks."
                ),
                "iterate": [
                    ("If you're in a crisis right now",
                     "I'm dealing with [specific situation]. Walk me through what to do today, this week, and over the next month."),
                    ("If you want communication scripts",
                     "Now give me what I should say to the team in our meeting tomorrow about this crisis."),
                    ("If you need admin coverage",
                     "Now help me draft an email to my AD about the situation."),
                ],
                "tip": "Communicate more, not less, when things go wrong. Coaches go quiet when "
                       "they're stressed and the silence creates a vacuum that gets filled with "
                       "rumor. Over-communicate.",
            },
            {
                "id": "legacy",
                "title": "Legacy and Program Building Beyond Wins",
                "use_case": "Build something that outlasts you and impacts lives.",
                "why": [
                    "This is the most important prompt in the book. Championships are great. The "
                    "real measure of a coach is the impact you have on young people's lives. The "
                    "win column fades. The phone calls from former players ten years later "
                    "don't.",
                ],
                "prompt": (
                    "Help me think about program building beyond winning games.\n"
                    "\n"
                    "PROGRAM IDENTITY:\n"
                    "Current reputation: [what people think now]\n"
                    "Desired reputation: [what you want them to think]\n"
                    "Gap: [what needs to change]\n"
                    "\n"
                    "ALUMNI CONNECTION: Stay connected, alumni events, former players\n"
                    "mentoring\n"
                    "COMMUNITY IMPACT: Service, youth clinics, feeder programs, community\n"
                    "pride\n"
                    "ACADEMIC EMPHASIS: GPA standards, study hall, celebrate academics,\n"
                    "college preparation beyond basketball\n"
                    "\n"
                    "LIFE SKILLS THROUGH BASKETBALL: Adversity, teamwork, feedback,\n"
                    "competing with integrity, leadership, resilience, discipline\n"
                    "\n"
                    "MEASURING REAL SUCCESS:\n"
                    "How many players graduate?\n"
                    "Do former players come back to support the program?\n"
                    "Are players becoming good adults?\n"
                    "Would you want your own child in this program?\n"
                    "\n"
                    "SUSTAINABILITY: Are you building a program or building around yourself?\n"
                    "Could it succeed if you left? Are values institutional, not personal?\n"
                    "\n"
                    "Reflect on: [What do you want former players to say in 20 years?]"
                ),
                "good": (
                    "A long-form reflection that includes specific actions you can take this "
                    "season to build the program you want. The output should challenge you on "
                    "whether your program could survive without you."
                ),
                "iterate": [
                    ("If you want action steps",
                     "Turn this into 5 things I can start doing this season to build the long-term program."),
                    ("If you want an alumni plan",
                     "Now give me a 12-month plan for building real relationships with our program alumni."),
                    ("If you want a community plan",
                     "Help me design a youth clinic or feeder program that builds the brand and the talent pipeline."),
                ],
                "tip": "Ask yourself: would your program survive if you left tomorrow? If the "
                       "answer is no, you're building around yourself, not building a program. "
                       "The legacy work makes you irreplaceable in spirit and replaceable in "
                       "role.",
            },
        ],
    },
]

# ---------------------------------------------------------------------------
# Back matter
# ---------------------------------------------------------------------------

# Quick Reference Card: (category, [(what you need, prompt-id)])
QUICK_REF = [
    ("BEFORE THE SEASON", [
        ("Define what you stand for as a coach", "core-philosophy"),
        ("Write your first team meeting letter", "season-letter"),
        ("Build team rules with players", "team-rules"),
        ("Run tryouts and make cuts", "tryouts-cuts"),
        ("Plan the whole season", "master-plan"),
        ("Run the parent meeting", "parent-meeting"),
        ("Brief your AD before the season", "ad-communication"),
        ("Build your coaching staff", "staff-management"),
    ]),
    ("BEFORE A GAME", [
        ("Build a scouting report", "scouting-report"),
        ("Game day checklist", "game-day-checklist"),
        ("Script your timeouts", "timeout-framework"),
        ("Pre-game mental routine for players", "pre-game-mental"),
    ]),
    ("DURING OR RIGHT AFTER A GAME", [
        ("Halftime structure", "halftime"),
        ("Post-game response (any scenario)", "post-game"),
    ]),
    ("WEEKLY DURING THE SEASON", [
        ("Practice plan", "practice-planning"),
        ("Film review session", "film-review"),
        ("In-game mental toughness drills", "mental-toughness"),
    ]),
    ("WHEN A PROBLEM HITS", [
        ("Tough conversation with a player", "tough-conversation"),
        ("Difficult player personality", "difficult-player"),
        ("Difficult parent situation", "difficult-parent"),
        ("Player gets injured", "injury-response"),
        ("Crisis (losing streak, chemistry)", "crisis-playbook"),
    ]),
    ("PLAYER DEVELOPMENT", [
        ("Individual development plans", "development-plan"),
        ("Mid-season player check-ins", "mid-season-check-in"),
        ("College recruiting communication", "recruiting"),
        ("Captain and leadership structure", "captains"),
        ("Media and interview skills", "media-skills"),
    ]),
    ("CULTURE AND BUILDING", [
        ("Team bonding ideas", "team-bonding"),
        ("Social media strategy", "social-media"),
        ("Program alignment across levels", "program-alignment"),
        ("Fundraising and boosters", "fundraising"),
    ]),
    ("END OF SEASON AND OFF-SEASON", [
        ("Off-season development plan", "off-season-plan"),
        ("Summer camp guidance", "summer-strategy"),
        ("End-of-season evaluation", "season-evaluation"),
        ("Long-term legacy thinking", "legacy"),
    ]),
]

QUICK_REF_INTRO = ("Don't have time to scan the whole book? Here's the lookup. "
                   "Find the situation. Use the prompt.")

CLOSING = {
    "title": "READY TO PUT THIS TO WORK?",
    "lines": [
        "You don't need more ideas.",
        "You need a system to organize the ones you already have.",
        "",
        "Start with Prompt [[core-philosophy]]. Fill in every bracket. Press send.",
        "Refine until it sounds like you.",
        "",
        "Clarity builds confidence. Confidence builds leadership.",
        "Most coaches react. Organized coaches anticipate.",
    ],
    "big_line": "The AI organizes. You coach.",
}


def numbered_prompts():
    """Yield (number, part, prompt) across all parts in book order."""
    n = 0
    for part in PARTS:
        for prompt in part["prompts"]:
            n += 1
            yield n, part, prompt


def prompt_numbers():
    """Map prompt id -> assigned number."""
    return {p["id"]: n for n, _part, p in numbered_prompts()}


def resolve_refs(text, numbers=None):
    """Replace [[prompt-id]] tokens with the prompt's number."""
    numbers = numbers or prompt_numbers()
    for pid, n in numbers.items():
        text = text.replace("[[%s]]" % pid, str(n))
    return text
