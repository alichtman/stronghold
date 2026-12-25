"""Prompts and messages in the terminal."""

import sys

import inquirer
from colorama import Fore, Style


def prompt_yes_no(top_line="", bottom_line=""):
	"""Ask a yes or no question and return True for yes.

	Use only bottom_line for a one-line question. Otherwise, it's the second line."""
	if top_line:
		print(Fore.GREEN + Style.BRIGHT + " " + top_line)
		message = Fore.GREEN + bottom_line + Fore.YELLOW
	else:
		message = Fore.GREEN + Style.BRIGHT + bottom_line + Fore.YELLOW

	answers = inquirer.prompt([inquirer.List("choice", message=message, choices=[" Yes", " No"])])

	# inquirer prints "Cancelled by user" and returns None on Ctrl-C.
	if answers is None:
		sys.exit(1)

	return answers["choice"].strip() == "Yes"


def print_section_header(title, color):
	"""Print a section header as wide as its title."""
	block = "#" * (len(title) + 2)
	print(color + Style.BRIGHT + block)
	print("#", title)
	print(block + "\n" + Style.RESET_ALL)


def print_confirmation(action):
	"""Print the action being taken in bright yellow."""
	print(Fore.YELLOW + Style.BRIGHT + action + Style.RESET_ALL + "\n")


def print_abort(config_type):
	"""Print that a section was aborted in bright red."""
	print(Fore.RED + Style.BRIGHT + "\nInvalid sudo password.", config_type, "configuration aborted." + Style.RESET_ALL)
