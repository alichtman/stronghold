"""The macOS settings Stronghold changes, shared by the walk-through and lockdown."""

import subprocess as sp

# Settings that could not be applied, listed at the end.
not_applied = []


def run(*command):
	"""Run a command, hiding its output but not its errors."""
	return sp.run(command, stdout=sp.PIPE)


def run_shell(command):
	"""Like run, for commands that need the shell to expand ~ or *."""
	return sp.run(command, shell=True, stdout=sp.PIPE)


def set_firewall(option, value):
	run("sudo", "/usr/libexec/ApplicationFirewall/socketfilterfw", option, value)


def macos_version():
	"""Return the major macOS version, such as 15."""
	return int(sp.run(["sw_vers", "-productVersion"], stdout=sp.PIPE, text=True).stdout.split(".")[0])


def authorize_sudo():
	"""Ask for the sudo password if needed. Return False if it was wrong."""
	return run("sudo", "-v").returncode == 0


###
# Firewall and services
###


def enable_firewall():
	set_firewall("--setglobalstate", "on")


def enable_firewall_logging():
	# macOS 15 removed this switch, so there is nothing to turn on there.
	if macos_version() < 15:
		set_firewall("--setloggingmode", "on")


def enable_stealth_mode():
	set_firewall("--setstealthmode", "on")


def reload_firewall():
	run("sudo", "pkill", "-HUP", "socketfilterfw")


def disable_service(label):
	"""Stop a launchd system service and keep it from starting again."""
	run("sudo", "launchctl", "disable", "system/" + label)
	# bootout reports an error when the service was not running; that is fine.
	sp.run(["sudo", "launchctl", "bootout", "system/" + label], capture_output=True)


def disable_ssh():
	# systemsetup -setremotelogin needs Full Disk Access on macOS 14 and later; launchctl does not.
	disable_service("com.openssh.sshd")


def disable_apache():
	disable_service("org.apache.httpd")


###
# System protection
###


def enable_gatekeeper():
	run("sudo", "spctl", "--global-enable")
	# macOS 15 removed rule labels. There, turning Gatekeeper on also allows Developer ID apps.
	if macos_version() < 15:
		run("sudo", "spctl", "--enable", "--label", "Developer ID")


def require_approval_for_signed_apps():
	set_firewall("--setallowsigned", "off")
	set_firewall("--setallowsignedapp", "off")


def disable_captive_portal():
	plist = "/Library/Preferences/SystemConfiguration/com.apple.captive.control"
	run("sudo", "defaults", "write", plist, "Active", "-bool", "false")


def enable_automatic_updates():
	# softwareupdated owns the checking switch and can drop its key, so use its own command.
	run("sudo", "softwareupdate", "--schedule", "on")
	# --schedule only turns on checking; these also download and install.
	for key in ["AutomaticDownload", "AutomaticallyInstallMacOSUpdates", "CriticalUpdateInstall", "ConfigDataInstall"]:
		run("sudo", "defaults", "write", "/Library/Preferences/com.apple.SoftwareUpdate", key, "-bool", "true")
	run("sudo", "defaults", "write", "/Library/Preferences/com.apple.commerce", "AutoUpdate", "-bool", "true")


###
# Metadata
###


def clear_language_data():
	run_shell("rm -rfv ~/Library/LanguageModeling/* ~/Library/Spelling/* ~/Library/Suggestions/*")


def block_language_data():
	run_shell("sudo chmod -R 000 ~/Library/LanguageModeling ~/Library/Spelling ~/Library/Suggestions")
	run_shell("sudo chflags -R uchg ~/Library/LanguageModeling ~/Library/Spelling ~/Library/Suggestions")


def clear_quicklook_cache():
	run("qlmanage", "-r", "cache")


def clear_downloads_history():
	run_shell(
		"sqlite3 ~/Library/Preferences/com.apple.LaunchServices.QuarantineEventsV2 'DELETE FROM LSQuarantineEvent'"
	)


def block_downloads_history():
	run_shell("sudo chflags schg ~/Library/Preferences/com.apple.LaunchServices.QuarantineEventsV2")


def clear_siri_analytics():
	# Only the database and its two journal files, not other files that start with its name.
	run_shell(
		"rm -fv ~/Library/Assistant/SiriAnalytics.db"
		" ~/Library/Assistant/SiriAnalytics.db-wal ~/Library/Assistant/SiriAnalytics.db-shm"
	)


###
# User safety
###


def lock_screen_immediately():
	# macOS no longer reads the screensaver askForPassword preferences. sysadminctl asks
	# for the login password, so its output stays visible.
	sp.run(["sysadminctl", "-screenLock", "immediate", "-password", "-"])
	# sysadminctl can exit 0 without changing anything, for example without the password.
	status = sp.run(["sysadminctl", "-screenLock", "status"], stdout=sp.PIPE, stderr=sp.STDOUT, text=True).stdout
	if "immediate" not in status:
		not_applied.append("Lock screen immediately. Run: sysadminctl -screenLock immediate -password -")


def show_file_extensions():
	run("defaults", "write", "NSGlobalDomain", "AppleShowAllExtensions", "-bool", "true")


def disable_cloud_saving():
	run("defaults", "write", "NSGlobalDomain", "NSDocumentSaveNewDocumentsToCloud", "-bool", "false")


def show_hidden_files():
	run("defaults", "write", "com.apple.finder", "AppleShowAllFiles", "-boolean", "true")


def disable_printer_sharing():
	run("cupsctl", "--no-share-printers")


def restart_finder():
	run("killAll", "Finder")
