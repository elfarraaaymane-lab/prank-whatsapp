"""Command Line Interface for prank-whatsapp."""

import argparse
import sys
from typing import Optional, List

from .read_more import generate_read_more
from .blank import generate_blank
from .zalgo import zalgo
from .flip import flip_text
from .system import get_system_message, list_system_templates
from .flooder import generate_pyramid, generate_flood_messages
from .wa_link import create_wa_link, create_prank_link
from .fake_chat import ChatConversation
from .automation import MessageDispatcher, SenderConfig, MockWhatsAppDriver


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prank-whatsapp",
        description="A powerful utility for WhatsApp pranks, generators, and simulations.",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available prank tools")

    # readmore
    rm_parser = subparsers.add_parser("readmore", help="Generate a Read More... prompt prank")
    rm_parser.add_argument("teaser", help="Text visible before 'Read more...'")
    rm_parser.add_argument("reveal", help="Text revealed after clicking")
    rm_parser.add_argument(
        "--length",
        type=int,
        default=4000,
        help="Zero-width padding length (default 4000)",
    )

    # blank
    b_parser = subparsers.add_parser("blank", help="Generate invisible / blank message")
    b_parser.add_argument(
        "--length",
        type=int,
        default=20,
        help="Number of blank characters (default 20)",
    )
    b_parser.add_argument(
        "--type",
        dest="char_type",
        default="zero_width",
        choices=["zero_width", "ltr_mark", "rtl_mark", "non_joiner", "joiner", "bom", "braille"],
        help="Type of invisible character",
    )

    # zalgo
    z_parser = subparsers.add_parser("zalgo", help="Generate glitch / zalgo text")
    z_parser.add_argument("text", help="Text to corrupt")
    z_parser.add_argument(
        "--intensity",
        default="medium",
        choices=["mini", "low", "medium", "high", "max"],
        help="Glitch intensity level",
    )
    z_parser.add_argument("--seed", type=int, default=None, help="Random seed for repeatability")

    # flip
    f_parser = subparsers.add_parser("flip", help="Flip text upside down")
    f_parser.add_argument("text", help="Text to flip")
    f_parser.add_argument(
        "--no-reverse",
        action="store_true",
        help="Do not reverse letter order (only invert characters)",
    )

    # system
    s_parser = subparsers.add_parser("system", help="Generate mock WhatsApp system notices")
    s_parser.add_argument(
        "--template",
        default="deleted",
        choices=list_system_templates(),
        help="System template type",
    )
    s_parser.add_argument("--contact", default="Contact", help="Contact name for templates")
    s_parser.add_argument(
        "--duration",
        type=int,
        default=42,
        help="Duration in seconds (for voice_note)",
    )

    # pyramid
    p_parser = subparsers.add_parser("pyramid", help="Generate text pyramid pattern")
    p_parser.add_argument("word", help="Word to build pyramid from")

    # flood
    fl_parser = subparsers.add_parser("flood", help="Generate or simulate message bursts")
    fl_parser.add_argument("text", help="Message text")
    fl_parser.add_argument("--count", type=int, default=5, help="Number of messages (default 5)")
    fl_parser.add_argument("--numbered", action="store_true", help="Add message numbering")
    fl_parser.add_argument("--recipient", default="+1234567890", help="Recipient phone number")
    fl_parser.add_argument(
        "--live",
        action="store_true",
        help="Disable dry-run mode (default is dry-run for safety)",
    )
    fl_parser.add_argument(
        "--delay",
        type=float,
        default=0.01,
        help="Delay between messages in seconds",
    )

    # link
    l_parser = subparsers.add_parser("link", help="Generate WhatsApp click-to-chat prank link")
    l_parser.add_argument("--phone", default="", help="Target phone number")
    l_parser.add_argument("--text", default="", help="Message text")
    l_parser.add_argument(
        "--prank",
        dest="prank_type",
        choices=["read_more", "blank", "zalgo", "flip", "system"],
        default=None,
        help="Embed a pre-generated prank type",
    )
    l_parser.add_argument(
        "--format",
        dest="format_type",
        default="wa.me",
        choices=["wa.me", "api", "web"],
        help="URL format style",
    )

    # fake-chat
    fc_parser = subparsers.add_parser("fake-chat", help="Create and export simulated chats")
    fc_parser.add_argument("--title", default="Demo Chat", help="Chat title")
    fc_parser.add_argument("--sender", default="Alice", help="Sender name")
    fc_parser.add_argument("--text", default="Hello!", help="Message text")
    fc_parser.add_argument(
        "--format",
        dest="export_format",
        default="txt",
        choices=["txt", "json", "html"],
        help="Export format",
    )

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    try:
        if args.command == "readmore":
            output = generate_read_more(args.teaser, args.reveal, padding_length=args.length)
            sys.stdout.write(output + "\n")

        elif args.command == "blank":
            output = generate_blank(length=args.length, char_type=args.char_type)
            sys.stdout.write(output + "\n")

        elif args.command == "zalgo":
            output = zalgo(args.text, intensity=args.intensity, seed=args.seed)
            sys.stdout.write(output + "\n")

        elif args.command == "flip":
            output = flip_text(args.text, reverse_order=not args.no_reverse)
            sys.stdout.write(output + "\n")

        elif args.command == "system":
            kwargs = {}
            if args.template in ("blocked", "security_code"):
                kwargs["contact"] = args.contact
            elif args.template == "voice_note":
                kwargs["duration_seconds"] = args.duration
            output = get_system_message(args.template, **kwargs)
            sys.stdout.write(output + "\n")

        elif args.command == "pyramid":
            output = generate_pyramid(args.word)
            sys.stdout.write(output + "\n")

        elif args.command == "flood":
            messages = generate_flood_messages(args.text, count=args.count, numbered=args.numbered)
            config = SenderConfig(
                delay=args.delay,
                dry_run=not args.live,
                max_messages=max(100, args.count + 10),
            )
            dispatcher = MessageDispatcher(MockWhatsAppDriver(), config=config)
            result = dispatcher.dispatch(args.recipient, messages)
            mode = "DRY-RUN" if result["dry_run"] else "LIVE"
            sys.stdout.write(
                f"[{mode}] Successfully processed {result['sent_count']}/{result['total_requested']} messages for {args.recipient}\n"
            )

        elif args.command == "link":
            if args.prank_type:
                output = create_prank_link(
                    phone=args.phone,
                    prank_type=args.prank_type,
                    format_type=args.format_type,
                    text=args.text,
                )
            else:
                output = create_wa_link(
                    phone=args.phone,
                    text=args.text,
                    format_type=args.format_type,
                )
            sys.stdout.write(output + "\n")

        elif args.command == "fake-chat":
            chat = ChatConversation(title=args.title)
            chat.add_message(sender=args.sender, text=args.text)
            if args.export_format == "txt":
                sys.stdout.write(chat.export_txt() + "\n")
            elif args.export_format == "json":
                sys.stdout.write(chat.export_json() + "\n")
            elif args.export_format == "html":
                sys.stdout.write(chat.export_html() + "\n")

        return 0

    except Exception as exc:
        sys.stderr.write(f"Error: {exc}\n")
        return 1
