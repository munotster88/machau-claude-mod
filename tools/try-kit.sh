#!/bin/bash
# Puts ONE reviewed commit of the kit in place of the installed one on a Mac, for a trial before the merge, and back again.
#   try-kit.sh        install the trial version
#   try-kit.sh back   put the version from before back
# Why not `claude plugin update`: both versions carry the same number, so it answers "already at the latest version" and changes nothing.
# Needs only what every Mac has (no git, no python). Nothing is swapped before the download's fingerprint is right.
# It deletes nothing: whatever has to make room is moved into a new folder with the time in its name, below before-trial.
set -u
COMMIT=6f41216395ca3076fad0040e048ca757513140c1
WANT=a2c4aab82353613c1580d314e2ba98cad439cb8ed18dbc41adb15619f932bc73 # of every file in machau-mod/ of that commit
CONF="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
KEEP="$HOME/.local/state/machau-mod/before-trial"

say() { printf '\n%s\n' "$1"; }
stop() { say "NOT CHANGED: $1 Please send a picture of this to whoever gave you the command."; exit 1; }
# One fingerprint over names and contents; .in_use is Claude's own note of running sessions.
print_of() { (cd "$1" 2>/dev/null && find . -type f -not -path './.in_use/*' | LC_ALL=C sort | while IFS= read -r f; do shasum -a 256 "$f"; done | shasum -a 256 | cut -d' ' -f1); }
# A new, empty folder of this run for everything that makes room.
aside() { mkdir -p "$KEEP" && mktemp -d "$KEEP/aside-$(date +%Y%m%d-%H%M%S).XXXXXX"; }
version_of() { plutil -extract version raw -o - "$1/.claude-plugin/plugin.json" 2>/dev/null; }

LIST="$CONF/plugins/installed_plugins.json"
[ -f "$LIST" ] || stop "the kit is not installed on this Mac (no plugin list)."
KIT='machau-mod@machau'
AT=$(plutil -extract "plugins.$KIT.0.installPath" raw -o - "$LIST" 2>/dev/null) || stop "the kit is not installed on this Mac."
case "$AT" in */plugins/cache/machau/machau-mod/*) ;; *) stop "the kit is in an unexpected folder ($AT)." ;; esac
[ -f "$AT/.claude-plugin/plugin.json" ] || stop "the installed kit's folder is empty ($AT)."
NOW=$(print_of "$AT")

if [ "${1:-}" = back ]; then
  [ "$NOW" = "$WANT" ] || { say "Nothing to do: the trial version is not installed, the kit is version $(version_of "$AT")."; exit 0; }
  [ -f "$KEEP/kit/.claude-plugin/plugin.json" ] || stop "the version from before is missing."
  [ "$(print_of "$KEEP/kit")" = "$(cat "$KEEP/fingerprint" 2>/dev/null)" ] || stop "the version from before is damaged."
  ASIDE=$(aside) || stop "no place to put the trial version aside."
  mv "$AT" "$ASIDE/trial" || stop "the folder could not be moved."
  mv "$KEEP/kit" "$AT" || { [ -e "$AT" ] && mv "$AT" "$ASIDE/half"; mv "$ASIDE/trial" "$AT"; stop "the version from before could not be put back."; }
  say "DONE: the kit from before the trial is back (version $(version_of "$AT")). Now quit Claude completely (Cmd+Q) and open it again."
  exit 0
fi

[ "$NOW" = "$WANT" ] && { say "Already there: the trial version of the kit (${COMMIT:0:7}) is installed. Quit Claude completely (Cmd+Q) and open it again if you have not done so yet."; exit 0; }

TMP=$(mktemp -d "${TMPDIR:-/tmp}/try-kit.XXXXXX") || stop "no temporary folder."
curl -fsSL -m 60 "https://codeload.github.com/munotster88/machau-claude-mod/tar.gz/$COMMIT" -o "$TMP/kit.tgz" || stop "the download did not work."
tar -xzf "$TMP/kit.tgz" -C "$TMP" || stop "the download is damaged."
NEW="$TMP/machau-claude-mod-$COMMIT/machau-mod"
[ "$(print_of "$NEW")" = "$WANT" ] || stop "the download is not the reviewed version."

ASIDE=$(aside) || stop "no place to keep the version from before."
cp -Rp "$AT" "$ASIDE/kit" && { [ ! -e "$ASIDE/kit/.in_use" ] || mv "$ASIDE/kit/.in_use" "$ASIDE/in_use"; } && [ "$(print_of "$ASIDE/kit")" = "$NOW" ] || stop "the version from before could not be kept."
if [ -e "$KEEP/kit" ]; then mv "$KEEP/kit" "$ASIDE/kit-of-an-earlier-run" || stop "the version from before could not be kept."; fi
mv "$ASIDE/kit" "$KEEP/kit" && printf '%s\n' "$NOW" > "$KEEP/fingerprint" || stop "the version from before could not be kept."
mv "$AT" "$ASIDE/old" || stop "the folder could not be moved."
undo() { [ -e "$AT" ] && mv "$AT" "$ASIDE/half"; mv "$ASIDE/old" "$AT"; stop "$1"; }
mv "$NEW" "$AT" || undo "the new version could not be put in place."
[ "$(print_of "$AT")" = "$WANT" ] || undo "the new version arrived incomplete."
say "DONE: the trial version of the kit (${COMMIT:0:7}) is installed and checked; the version from before ($(version_of "$KEEP/kit")) is kept. Now quit Claude completely (Cmd+Q) and open it again."
