#!/bin/sh
set -eu
claude mcp add --transport http fountly https://mcp.fountly.dev/mcp
claude mcp login fountly
