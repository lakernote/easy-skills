# Existing systems

How to get answers from a system that already exists.

## Find the ways in

Search for where things are registered, because folder names and READMEs leave things out:

- Routes, handlers, consumers, subscribers, schedules, commands, exported functions, UI event bindings.
- The start-up code. It shows what is really switched on.
- Deployment files, which may start the same code in several roles.

Then separate three things: what exists in the code, what is enabled by configuration, and what is used in production. Dead and disabled paths are worth one line each so that nobody studies them by accident.

## Follow the real path

Start at one way in and follow the calls until the result is stored or sent. Go through interfaces to the implementation that is actually wired in.

Go into libraries when they decide timeouts, retries, confirmation, threading, or ordering. The version in use matters, so read the locked version. If you had to stop, say where.

When sources disagree, trust them in this order: observed behavior, code, configuration, tests, documents, names. Report the disagreement, because someone is probably relying on the wrong one.

## Find the value in effect

For every setting that changes behavior:

1. Find the default in the code.
2. Find every override: files, environment variables, deployment definitions, flags, remote configuration.
3. Work out which one wins in each environment.
4. **Check that the name being set is the name being read.** A misspelled or outdated setting looks configured and does nothing.

Show it like this:

| Setting | Default | Production | Set in | Note |
|---|---|---|---|---|
| `worker.count` | 4 | **4** | `deploy.yaml` sets `workers.count: 16` | Name does not match, so it has no effect |

Without access to an environment's configuration, write *unknown* instead of assuming the default.

## Test what you doubt

If an important claim rests on how a library or language behaves, a ten-line program settles it faster than an argument. Write it in a scratch folder outside the repository, or in an ignored folder if you cannot write elsewhere. Use the same version, and delete it afterwards. To test the system's own code, load the real module and replace only what it talks to with local stand-ins. Say in the document what was tested and what was only read.

Never test against a live environment unless the user asked for that.

## Reading order

For a system someone is taking over, finish with the order to learn it in, the first few files to read, and one small safe change that would exercise the main flow.
