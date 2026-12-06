#!/usr/bin/env python3

import argparse
import datetime
import html
import re


def parse_changelog(changelog_path):
    version_re = re.compile(r'([\d.-]+)\s+(\w+)?\s*\((\d{2}.\d{2}\.\d{2})\)')
    entry_re = re.compile(r'-\s(.*)')

    with open(changelog_path, "r", encoding="utf-8") as f:
        changelog_lines = f.read().splitlines()

    releases = []
    release = None
    for l in changelog_lines:
        version_match = version_re.match(l)
        entry_match = entry_re.match(l)
        if version_match is not None:
            version, prerelease, date = version_match.groups()
            release = (version,
                       prerelease,
                       datetime.datetime.strptime(date, '%d.%m.%y').date(),
                       [])
            releases.append(release)
        elif entry_match is not None and release is not None:
            release[3].append(entry_match.group(1))

    return releases


def release_xml(version, prerelease, date, changes):
    ver_str = version if prerelease is None else f"{version}~{prerelease}"
    lines = [
        f'  <release version="{html.escape(ver_str, quote=True)}" date="{date.isoformat()}">',
        '    <description>',
        '      <ul>',
    ]
    for c in changes:
        lines.append(f'        <li>{html.escape(c)}</li>')
    lines += [
        '      </ul>',
        '    </description>',
        '  </release>',
    ]
    return '\n'.join(lines)


def changelog_xml(changelog, max_items=None):
    if max_items is not None:
        changelog = changelog[:max_items]
    body = '\n'.join(release_xml(*rel) for rel in changelog)
    if body:
        return '<releases>\n' + body + '\n</releases>'
    return '<releases/>'


def update_metadata(metadata_path, changelog, max_items=None):
    with open(metadata_path, "r", encoding="utf-8") as f:
        content = f.read()

    replacement = changelog_xml(changelog, max_items)
    new_content, count = re.subn(
        r'<releases\b[^>]*/>|<releases\b[^>]*>.*?</releases>',
        replacement,
        content,
        count=1,
        flags=re.DOTALL,
    )
    if count == 0:
        if '</component>' in content:
            new_content = content.replace('</component>', replacement + '\n</component>', 1)
        else:
            raise RuntimeError('No <component> root found in metadata')

    with open(metadata_path, "w", encoding="utf-8") as f:
        if not new_content.startswith('<?xml'):
            f.write('<?xml version="1.0" encoding="utf-8"?>\n')
        f.write(new_content)


def main():
    ap = argparse.ArgumentParser("Parse Telegram changelog")
    ap.add_argument("-c", "--changelog-path", default="changelog.txt")
    ap.add_argument("-m", "--metadata-path", default="lib/xdg/org.telegram.desktop.metainfo.xml")
    ap.add_argument("-n", "--num-releases", type=int, default=None)
    args = ap.parse_args()
    update_metadata(args.metadata_path,
                    parse_changelog(args.changelog_path),
                    max_items=args.num_releases)


if __name__ == "__main__":
    main()
