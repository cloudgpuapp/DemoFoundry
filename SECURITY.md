# Security

## Reporting a vulnerability

Please report security issues privately through GitHub: on this repository, open **Security → Report a vulnerability**. Don't open a public issue for them.

Include what an attacker could do, how to reproduce it, and the version (tag or commit) you tested. You should hear back within a week.

## Scope

DemoFoundry runs on your own machine, driven by your coding agent. Things worth reporting include:

- The engine (`skills/demofoundry/engine`) running commands or writing files outside the product repo it was pointed at.
- Generated compositions or proof pages loading code from somewhere other than what the skill documents.
- API keys for narration services (ElevenLabs, HeyGen) being written to disk, logged or sent anywhere other than that service.

Out of scope: issues in HyperFrames, Kokoro or other upstream tools (report them upstream), and what an agent does when a user tells it to.

## Supported versions

Only the latest release gets fixes.
