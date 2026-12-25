"""The stronghold command."""

import sys
from importlib.metadata import version

import click

from .lockdown import run_lockdown
from .screens import final_configuration, splash_intro
from .settings import not_applied
from .walkthrough import run_walkthrough


@click.command(context_settings={"help_option_names": ["-h", "-help"]})
@click.option("-lockdown", is_flag=True, default=False, help="Set secure configuration without user interaction.")
@click.option("-v", is_flag=True, default=False, help="Display version and author information and exit.")
def cli(lockdown, v):
	"""Securely configure your Mac.

	Developed by Aaron Lichtman -> (Github: alichtman)"""
	if v:
		print("stronghold v{} by Aaron Lichtman -> Github: alichtman".format(version("stronghold")))
		sys.exit()

	if lockdown:
		run_lockdown()
	else:
		splash_intro()
		run_walkthrough()

	final_configuration(not_applied)
	sys.exit(1 if not_applied else 0)
