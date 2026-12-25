"""Asks about each setting and applies the ones the user wants."""

from time import sleep

from colorama import Fore

from . import settings
from .ui import print_abort, print_confirmation, print_section_header, prompt_yes_no


def offer(question, detail, confirmation, apply, apply_on=True):
	"""Ask a question, and apply the setting if the answer is apply_on."""
	if prompt_yes_no(question, detail) == apply_on:
		print_confirmation(confirmation)
		apply()


def run_walkthrough():
	firewall_config()
	system_protection_config()
	metadata_storage_config()
	user_safety_config()


def firewall_config():
	print_section_header("FIREWALL", Fore.BLUE)

	if not prompt_yes_no("-> Turn on firewall?", "This helps protect your Mac from being attacked over the internet."):
		return

	print_confirmation("Enabling firewall...")
	if not settings.authorize_sudo():
		print_abort("Firewall")
		sleep(1)
		return
	settings.enable_firewall()

	offer(
		"-> Turn on logging?",
		"If there IS an infection, logs are useful for determining the source.",
		"Enabling logging...",
		settings.enable_firewall_logging,
	)
	offer(
		"-> Turn on stealth mode?",
		"Your Mac will not respond to ICMP ping requests or connection attempts from closed TCP and UDP networks.",
		"Enabling stealth mode...",
		settings.enable_stealth_mode,
	)
	offer(
		"-> Do you use SSH?",
		"If no, remote login will be turned off.",
		"Disabling ssh daemon...",
		settings.disable_ssh,
		apply_on=False,
	)
	offer(
		"-> Do you want Apache to autostart?",
		"Apache is a web server. If you are unfamiliar with it, disable it.",
		"Disabling httpd...",
		settings.disable_apache,
		apply_on=False,
	)

	print_confirmation("Resetting firewall to finalize changes...")
	settings.reload_firewall()


def system_protection_config():
	print_section_header("GENERAL SYSTEM PROTECTION", Fore.BLUE)

	offer(
		"-> Enable Gatekeeper?",
		"Defend against malware by enforcing code signing and verifying downloaded applications before letting them to run.",
		"Enabling Gatekeeper...",
		settings.enable_gatekeeper,
	)
	offer(
		"-> Prevent automatic software whitelisting?",
		"Both built-in and downloaded software will require user approval for whitelisting.",
		"Preventing automatic whitelisting...",
		settings.require_approval_for_signed_apps,
	)
	offer(
		"-> Disable Captive Portal Assistant and force login through browser on untrusted networks?",
		"Captive Portal could be triggered and direct you to a malicious site WITHOUT any user interaction.",
		"Disabling Captive Portal Assistant...",
		settings.disable_captive_portal,
	)
	offer(
		"-> Turn on automatic software updates?",
		"macOS, security and App Store updates install on their own. Your Mac may restart to finish.",
		"Turning on automatic software updates...",
		settings.enable_automatic_updates,
	)


def metadata_storage_config():
	print_section_header("METADATA STORAGE", Fore.BLUE)

	offer(
		"-> Clear language modeling metadata?",
		"This includes user spelling, typing and suggestion data.",
		"Removing language modeling data...",
		settings.clear_language_data,
	)
	offer(
		"",
		"-> Disable language modeling data collection?",
		"Disabling language modeling data collection...",
		settings.block_language_data,
	)
	offer(
		"-> Clear QuickLook metadata?",
		"This resets the Quick Look thumbnail cache.",
		"Removing QuickLook metadata...",
		settings.clear_quicklook_cache,
	)
	offer("", "-> Clear Downloads metadata?", "Removing Downloads metadata...", settings.clear_downloads_history)
	offer(
		"",
		"-> Disable metadata collection from Downloads?",
		"Disabling Quarantine data collection from downloaded files...",
		settings.block_downloads_history,
	)
	offer("", "-> Clear SiriAnalytics database?", "Clearing SiriAnalytics database...", settings.clear_siri_analytics)


def user_safety_config():
	print_section_header("USER SAFETY", Fore.BLUE)

	offer(
		"-> Lock Mac as soon as screen saver starts?",
		"If your screen is black or on screensaver mode, you'll be prompted for a password to login every time.",
		"Configuring account lock on screensaver...",
		settings.lock_screen_immediately,
	)
	offer(
		"-> Display all file extensions?",
		"This prevents malware from disguising itself as another file type.",
		"Configuring display of all file extensions...",
		settings.show_file_extensions,
	)
	offer(
		"-> Disable saving to the cloud by default?",
		"This prevents sensitive documents from being unintentionally stored on the cloud.",
		"Disabling cloud saving by default...",
		settings.disable_cloud_saving,
	)
	offer(
		"-> Show hidden files in Finder?",
		"This lets you see all files on the system without having to use the terminal.",
		"Displaying hidden files in Finder...",
		settings.show_hidden_files,
	)
	offer(
		"-> Disable printer sharing?",
		"Offers redundancy in case the Firewall was not configured.",
		"Disabling printer sharing...",
		settings.disable_printer_sharing,
	)

	print_confirmation("Resetting Finder to finalize changes...")
	settings.restart_finder()
