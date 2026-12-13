#!/bin/sh
# Requires curl and jq.
set -eu
data=$(curl -fsS --max-time 20 'https://api.fountly.dev/v1/public/streams/02152d5783dd44beac70a4d951be7e37/facts?heading=*')
printf '%s\n' "$data" | jq -e '.headings[].facts[] | {statement, writer_source_url, fountly_url}'
