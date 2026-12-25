"""The opening and closing screens."""

import sys
from shutil import get_terminal_size

from colorama import Fore, Style

from .ui import print_section_header, prompt_yes_no

CASTLE = (
	"           \x1b[38;5;74m██\x1b[0m           \x1b[0m\n"
	"           \x1b[38;5;74m█████▄▄▄\x1b[0m     \x1b[0m\n"
	"           \x1b[38;5;74m████████████▄\x1b[0m\n"
	"           \x1b[38;5;74m█████▀▀▀▀\x1b[0m    \x1b[0m\n"
	"           \x1b[38;5;74m██\x1b[0m           \x1b[0m\n"
	"\x1b[38;5;74m▄▄▄\x1b[0m  \x1b[38;5;74m▄▄▄\x1b[0m  \x1b[38;5;74m▄██\x1b[0m   \x1b[38;5;74m▄▄▄\x1b[0m  \x1b[38;5;74m▄▄▄\x1b[0m\n"
	"\x1b[38;5;75m███\x1b[0m  \x1b[38;5;75m███\x1b[0m  \x1b[38;5;75m███▀\x1b[0m  \x1b[38;5;75m███\x1b[0m  \x1b[38;5;75m███\x1b[0m\n"
	"\x1b[38;5;75m████████████████████████\x1b[0m\n"
	"\x1b[38;5;75m████████████████████████\x1b[0m\n"
	"\x1b[38;5;75m████████████████████████\x1b[0m\n"
	" \x1b[38;5;75m▀▀██████████████████▀▀\x1b[0m \x1b[0m\n"
	"   \x1b[38;5;75m██████████████████\x1b[0m   \x1b[0m\n"
	"  \x1b[38;5;75m████████▀\x1b[0m  \x1b[38;5;75m▀████████\x1b[0m  \x1b[0m\n"
	"  \x1b[38;5;75m███████\x1b[0m      \x1b[38;5;75m███████\x1b[0m  \x1b[0m\n"
	" \x1b[38;5;75m▄███████\x1b[0m      \x1b[38;5;75m███████\x1b[0m  \x1b[0m\n"
	" \x1b[38;5;75m████████\x1b[0m      \x1b[38;5;75m████████\x1b[0m \x1b[0m\n"
	" \x1b[38;5;75m████████▄▄▄▄▄▄████████\x1b[0m \x1b[0m\n"
	"\x1b[38;5;75m▄██████████████████████▄\x1b[0m\n"
	"\x1b[38;5;75m████████████████████████\x1b[0m\n"
	"\x1b[38;5;75m████████████████████████\x1b[0m\n"
)

WORDMARK = (
	"\n .d8888b.  888                                      888               888      888 \n"
	"d88P  Y88b 888                                      888               888      888 \n"
	"Y88b.      888                                      888               888      888 \n"
	' "Y888b.   888888 888d888 .d88b.  88888b.   .d88b.  88888b.   .d88b.  888  .d88888  \n'
	'    "Y88b. 888    888P"  d88""88b 888 "88b d88P"88b 888 "88b d88""88b 888 d88" 888  \n'
	'      "888 888    888    888  888 888  888 888  888 888  888 888  888 888 888  888  \n'
	"Y88b  d88P Y88b.  888    Y88..88P 888  888 Y88b 888 888  888 Y88..88P 888 Y88b 888  \n"
	' "Y8888P"   "Y888 888     `Y88P\'  888  888  `Y88888 888  888  `Y88P\'  888  `Y88888  \n'
	"                                                888 \n"
	"                                           Y8b d88P \n"
	'                                            "Y88P\n'
)


def print_logo():
	"""Print the castle and wordmark, side by side if they fit."""
	if get_terminal_size().columns >= 112:
		wordmark_lines = WORDMARK.strip("\n").splitlines()
		for row, castle_line in enumerate(CASTLE.splitlines()):
			text = wordmark_lines[row - 4] if 4 <= row < 4 + len(wordmark_lines) else ""
			print(castle_line + "    " + Fore.GREEN + Style.BRIGHT + text + Style.RESET_ALL)
		print()
	else:
		print(CASTLE)
		print(Fore.GREEN + Style.BRIGHT + WORDMARK + Style.RESET_ALL)


def splash_intro():
	"""Introduce Stronghold and exit unless the user wants to continue."""
	print_logo()
	print(Fore.RED + Style.BRIGHT + "Built by Aaron Lichtman. (Github: alichtman)\n" + Style.RESET_ALL)

	print(Fore.BLUE + Style.BRIGHT + "Stronghold is a security configuration tool for macOS 14 and later.")
	print("You may be asked for a sudo password." + Style.RESET_ALL + "\n")

	print_section_header("BEFORE STARTING", Fore.RED)

	print(Fore.RED + Style.BRIGHT + "\t0. Make the terminal window as large as possible.")
	print("\t1. Ensure you have up-to-date system backups.")
	print("\t2. Read the prompts carefully.\n" + Style.RESET_ALL)

	if not prompt_yes_no(bottom_line="I have read the above carefully and want to continue"):
		sys.exit(0)


def final_configuration(not_applied):
	"""Print the remaining steps, and any settings that could not be applied."""
	print_section_header("FINAL CONFIGURATION STEPS", Fore.BLUE)

	print(
		Fore.RED
		+ Style.BRIGHT
		+ "WARNING: Secure Configuration not complete! At a minimum, a full restart is necessary."
		+ Style.RESET_ALL
	)
	print(Fore.YELLOW + Style.BRIGHT + "\nNEXT STEPS...\n")
	print("1. Fully disable Siri: https://apple.stackexchange.com/a/258981")
	print("2. Enable FileVault. (Check if it's enabled by running `$ fdesetup status`)")
	print("3. Make sure everything in the Settings > Sharing menu is disabled if you're not using it.")
	print(
		"4. For the most secure configuration, check out Objective-See's Free OSX Security Tools: "
		"https://objective-see.com/products.html"
	)
	print(
		"\nIf you have any suggestions for stronghold, open an issue at: "
		"https://github.com/alichtman/stronghold/issues/new" + Style.RESET_ALL
	)
	if not_applied:
		print(Fore.RED + Style.BRIGHT + "\nNOT APPLIED:\n" + "\n".join(not_applied) + Style.RESET_ALL)
