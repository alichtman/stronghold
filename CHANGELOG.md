# Change Log

## [v2.0](https://github.com/alichtman/stronghold/releases/tag/v2.0) (2026-12-25)

### What's Changed
* Remove reference to stronghold-script by @punkeel in https://github.com/alichtman/stronghold/pull/57
* Added options to disable sshd and httpd if not needed by @royari in https://github.com/alichtman/stronghold/pull/60
* Left Padding Fix For Original Logo by @zlichtman in https://github.com/alichtman/stronghold/pull/73
* Fix identity comparison with string literal in prompt_yes_no by @Qrytics in https://github.com/alichtman/stronghold/pull/76
* Make Stronghold work on macOS 14 and later by @zlichtman in https://github.com/alichtman/stronghold/pull/77
* Add a release workflow and build with uv by @alichtman in https://github.com/alichtman/stronghold/pull/78
* Test on Python 3.13 and 3.15, once per change by @alichtman in https://github.com/alichtman/stronghold/pull/80
* Lint and format with ruff by @alichtman in https://github.com/alichtman/stronghold/pull/81
* Split up cli.py by @alichtman in https://github.com/alichtman/stronghold/pull/83

### New Contributors
* @punkeel made their first contribution in https://github.com/alichtman/stronghold/pull/57
* @royari made their first contribution in https://github.com/alichtman/stronghold/pull/60
* @zlichtman made their first contribution in https://github.com/alichtman/stronghold/pull/73
* @Qrytics made their first contribution in https://github.com/alichtman/stronghold/pull/76

**Full Changelog**: https://github.com/alichtman/stronghold/compare/v1.5...v2.0

## [v1.5](https://github.com/alichtman/stronghold/tree/v1.5) (2018-05-30)
[Full Changelog](https://github.com/alichtman/stronghold/compare/v1.4...v1.5)

**Fixed bugs:**

- Does stronghold work with macOS 10.12.6? [\#42](https://github.com/alichtman/stronghold/issues/42)

## [v1.4](https://github.com/alichtman/stronghold/tree/v1.4) (2018-05-30)
[Full Changelog](https://github.com/alichtman/stronghold/compare/v1.3...v1.4)

**Merged pull requests:**

- Pypi setup fixes [\#49](https://github.com/alichtman/stronghold/pull/49) ([alichtman](https://github.com/alichtman))

## [v1.3](https://github.com/alichtman/stronghold/tree/v1.3) (2018-05-30)
[Full Changelog](https://github.com/alichtman/stronghold/compare/v1.1.1...v1.3)

**Implemented enhancements:**

- Add Siri Enabled Warning [\#40](https://github.com/alichtman/stronghold/issues/40)
- Add FileVault Not Enabled Warning [\#38](https://github.com/alichtman/stronghold/issues/38)
- Disable Printer Sharing [\#37](https://github.com/alichtman/stronghold/issues/37)
- Clear Siri Data [\#34](https://github.com/alichtman/stronghold/issues/34)
- Enable Gatekeeper [\#22](https://github.com/alichtman/stronghold/issues/22)
- Load more security tools with \[ homebrew / pip / ... \]  [\#7](https://github.com/alichtman/stronghold/issues/7)

**Fixed bugs:**

- Possible bug: restart keeps getting interrupted [\#43](https://github.com/alichtman/stronghold/issues/43)
- Clear Downloads Metadata bug [\#35](https://github.com/alichtman/stronghold/issues/35)
- Fix "Disabling metadata logging" function errors [\#3](https://github.com/alichtman/stronghold/issues/3)

**Closed issues:**

- Warn if Remote Login is Enabled [\#47](https://github.com/alichtman/stronghold/issues/47)
- Add to awesome-macadmin-tools [\#44](https://github.com/alichtman/stronghold/issues/44)
- Add FEATURED IN: macOS\_Sec\_Priv DrDuh to README [\#41](https://github.com/alichtman/stronghold/issues/41)
- Add prompt for bash script [\#39](https://github.com/alichtman/stronghold/issues/39)
- Issues/PR Template + Contributing.md [\#36](https://github.com/alichtman/stronghold/issues/36)
- GUI [\#33](https://github.com/alichtman/stronghold/issues/33)
- Travis CI? [\#30](https://github.com/alichtman/stronghold/issues/30)
- Next Release [\#29](https://github.com/alichtman/stronghold/issues/29)
- README Updates [\#20](https://github.com/alichtman/stronghold/issues/20)

**Merged pull requests:**

- Add Feature Request Issue and Contributing.md and Code of Conduct [\#48](https://github.com/alichtman/stronghold/pull/48) ([alichtman](https://github.com/alichtman))
- Improved Final Configuration [\#46](https://github.com/alichtman/stronghold/pull/46) ([alichtman](https://github.com/alichtman))
- Fix for Sudo Reboot Bug \#43 [\#45](https://github.com/alichtman/stronghold/pull/45) ([alichtman](https://github.com/alichtman))

## [v1.1.1](https://github.com/alichtman/stronghold/tree/v1.1.1) (2018-04-06)
**Fixed bugs:**

- screensaver setting commands not functional on high sierra [\#15](https://github.com/alichtman/stronghold/issues/15)
- Firewall sudo password incorrect bug [\#6](https://github.com/alichtman/stronghold/issues/6)

**Closed issues:**

- Restart prompt at end of program. [\#28](https://github.com/alichtman/stronghold/issues/28)
- Top line bold, bottom line not bold. [\#27](https://github.com/alichtman/stronghold/issues/27)
- List prompt gets cut off if too long. Opened issue on repo [\#24](https://github.com/alichtman/stronghold/issues/24)
- Update pypi readme to github markdown [\#21](https://github.com/alichtman/stronghold/issues/21)
- Add more CLI options [\#18](https://github.com/alichtman/stronghold/issues/18)
- Wrap text dynamically for prints [\#12](https://github.com/alichtman/stronghold/issues/12)
- Homebrew Release [\#11](https://github.com/alichtman/stronghold/issues/11)
- PiPy README not displaying correctly [\#10](https://github.com/alichtman/stronghold/issues/10)
- \*\*Maybe\*\* replace "\[Y/n\]" with pick [\#5](https://github.com/alichtman/stronghold/issues/5)
- README Additions [\#4](https://github.com/alichtman/stronghold/issues/4)
- UI Improvement [\#2](https://github.com/alichtman/stronghold/issues/2)
- Add a "help" option for each question [\#1](https://github.com/alichtman/stronghold/issues/1)

**Merged pull requests:**

- Click CLI added [\#32](https://github.com/alichtman/stronghold/pull/32) ([alichtman](https://github.com/alichtman))
- UI Update + Control Flow relating to sudo passwords [\#31](https://github.com/alichtman/stronghold/pull/31) ([alichtman](https://github.com/alichtman))
- Added more featured repos [\#26](https://github.com/alichtman/stronghold/pull/26) ([alichtman](https://github.com/alichtman))
- Added pick and choose options [\#25](https://github.com/alichtman/stronghold/pull/25) ([alichtman](https://github.com/alichtman))
- README.md for pypi [\#23](https://github.com/alichtman/stronghold/pull/23) ([alichtman](https://github.com/alichtman))
- Update README [\#19](https://github.com/alichtman/stronghold/pull/19) ([alichtman](https://github.com/alichtman))
- fixed constant errors [\#17](https://github.com/alichtman/stronghold/pull/17) ([alichtman](https://github.com/alichtman))
- Add CLI for help and constants file for strings [\#16](https://github.com/alichtman/stronghold/pull/16) ([alichtman](https://github.com/alichtman))
- Name change to stronghold [\#14](https://github.com/alichtman/stronghold/pull/14) ([alichtman](https://github.com/alichtman))
- Added user\_metadata\_removal methods, refactored printing methods, cle… [\#9](https://github.com/alichtman/stronghold/pull/9) ([alichtman](https://github.com/alichtman))



\* *This Change Log was automatically generated by [github_changelog_generator](https://github.com/skywinder/Github-Changelog-Generator)*