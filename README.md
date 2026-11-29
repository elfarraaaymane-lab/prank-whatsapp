# prank-whatsapp

A comprehensive Python toolkit and CLI for WhatsApp pranks, text generators, chat simulations, and automation testing.

---

## Features

1. **Read More... Expander Prank (`read_more`)**
   - Injects invisible zero-width padding characters (`\u200e`) into messages to force WhatsApp to collapse text behind a `... Read more` button.
   - Reveal your punchline only after the recipient taps `Read more`.

2. **Invisible / Ghost Messages (`blank`)**
   - Bypass WhatsApp's restriction preventing empty messages using unicode zero-width spaces, marks, or braille blank spaces (`\u2800`).
   - Validate and clean invisible prank messages.

3. **Glitch / Zalgo Text Generator (`zalgo`)**
   - Applies combining diacritics above, through, and below text to give a spooky or corrupted glitch effect in WhatsApp chat bubbles.
   - Configurable intensity levels: `mini`, `low`, `medium`, `high`, `max`.

4. **Upside Down / Inverted Text (`flip`)**
   - Inverts characters upside down and reverses letter order for upside-down reading.
   - Supports letters, numbers, and common punctuation with two-way `flip_text` and `unflip_text`.

5. **Fake WhatsApp System Notices (`system`)**
   - Generates mock WhatsApp notices and status bars:
     - Deleted message mock (`_🚫 This message was deleted_`)
     - End-to-end encryption notice banner
     - Interactive-looking fake voice notes with progress scrubber (`▶ 🔘──────── 0:42`)
     - Fake blocked contact notice
     - Fake security code change notice
     - Fake missed voice/video call notices

6. **Flooder & Text Patterns (`flooder`)**
   - Generates numbered message sequences, word bombs, and pyramid/diamond expanding text patterns.
   - Payload size estimation for safe delivery.

7. **Fake Chat Simulator & Exporter (`fake_chat`)**
   - Construct fake WhatsApp chats with multiple participants, custom timestamps, and system notices.
   - Export to WhatsApp TXT export format (iOS bracketed style and Android standard style).
   - Export to JSON.
   - Export to an interactive, WhatsApp Web-styled dark mode HTML preview.

8. **WhatsApp Direct Link Generator (`wa_link`)**
   - Generates `https://wa.me/` and `https://api.whatsapp.com/` click-to-chat links with pre-filled prank payloads.
   - Parses existing WhatsApp links.

9. **Safe Automation & Dispatcher (`automation`)**
   - Simulation mode with `MockWhatsAppDriver` for unit tests and dry runs.
   - `MessageDispatcher` with delay throttling, rate limiting, and failure handling.

---

## Installation

```bash
# Editable install
pip install --no-build-isolation -e .
```

No external runtime dependencies are required; `prank-whatsapp` relies solely on the Python standard library.

---

## CLI Usage

You can use `prank-whatsapp` directly from the command line:

```bash
# Read More Prank
prank-whatsapp readmore "I have a big secret to tell you..." "Just kidding! 😂"

# Blank / Invisible Message
prank-whatsapp blank --length 20 --type zero_width

# Glitch / Zalgo Text
prank-whatsapp zalgo "Your phone is cursed!" --intensity high

# Upside Down Text
prank-whatsapp flip "Can you read this?"

# Fake System Notices
prank-whatsapp system --template deleted
prank-whatsapp system --template voice_note --duration 45
prank-whatsapp system --template blocked --contact "Alice"

# Pyramid Text Pattern
prank-whatsapp pyramid "PRANK"

# Flood / Burst (Dry Run Mode)
prank-whatsapp flood "Wake up!" --count 5 --numbered

# Direct WhatsApp Link with Prank Payload
prank-whatsapp link --phone "+1234567890" --prank system

# Fake Chat Export (TXT, JSON, or HTML)
prank-whatsapp fake-chat --title "Funny Chat" --sender "Bob" --text "Hey there!" --format html
```

Or run via module syntax:

```bash
python3 -m prank_whatsapp --help
```

---

## Python API Usage

```python
from prank_whatsapp import (
    generate_read_more,
    generate_blank,
    zalgo,
    flip_text,
    get_system_message,
    ChatConversation,
    create_wa_link,
)

# 1. Read more prank
msg = generate_read_more("Check this out...", "Surprise! 🎉")

# 2. Blank message
invisible = generate_blank(length=10)

# 3. Zalgo text
spooky = zalgo("Glitch in the matrix", intensity="medium")

# 4. Flip text
flipped = flip_text("Hello WhatsApp")

# 5. Fake voice note
audio = get_system_message("voice_note", duration_seconds=30)

# 6. Fake Chat
chat = ChatConversation("My Group")
chat.add_message("Alice", "Did you hear the news?")
chat.add_message("Bob", "What news?")
txt_export = chat.export_txt()
html_preview = chat.export_html()

# 7. WhatsApp Click-to-Chat Link
link = create_wa_link(phone="+1234567890", text=msg)
```

---

## Testing

To run the complete test suite:

```bash
python3 -m unittest discover tests -v
```

All 97 unit tests cover every module, edge case, and CLI command.
