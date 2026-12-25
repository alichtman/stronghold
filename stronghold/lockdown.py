"""Applies the secure configuration without asking questions."""

from colorama import Fore

from . import settings
from .ui import print_confirmation, print_section_header


def run_lockdown():
	print("----------")
	print_section_header("LOCKDOWN", Fore.BLUE)
	print_confirmation("Set secure configuration without user interaction.")

	settings.authorize_sudo()

	# Firewall
	settings.enable_firewall()
	settings.enable_firewall_logging()
	settings.enable_stealth_mode()
	settings.reload_firewall()

	# System protection
	settings.enable_gatekeeper()
	settings.require_approval_for_signed_apps()
	settings.disable_captive_portal()
	settings.enable_automatic_updates()

	# Metadata
	settings.clear_language_data()
	settings.clear_quicklook_cache()
	settings.clear_downloads_history()

	# Services
	settings.disable_ssh()
	settings.disable_apache()

	# User safety
	settings.lock_screen_immediately()
	settings.show_file_extensions()
	settings.disable_cloud_saving()
	settings.show_hidden_files()
	settings.restart_finder()
