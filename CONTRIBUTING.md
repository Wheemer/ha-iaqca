# Contribution guidelines

Contributing to this project should be as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features

## IMPORTANT! Install development environment first

When making changes in code, please use the existing development environment — this will save you from many errors and help create more convenient code to support. To install the environment, run the `./scripts/setup` script.

## Github is used for everything

Github is used to host code, to track issues and feature requests, as well as accept pull requests.

Pull requests are the best way to propose changes to the codebase.

1. Fork the repo and create your branch from `main`.
2. If you've changed something, update the documentation.
3. Make sure your code lints (using black).
4. Test you contribution.
5. Issue that pull request!

## Any contributions you make will be under the MIT Software License

In short, when you submit code changes, your submissions are understood to be under the same [MIT License](http://choosealicense.com/licenses/mit/) that covers the project. Feel free to contact the maintainers if that's a concern.

## Report bugs using Github's [issues](../../issues)

GitHub issues are used to track public bugs.
Report a bug by [opening a new issue](../../issues/new/choose); it's that easy!

## Write bug reports with detail, background, and sample code

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can.
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

People *love* thorough bug reports. I'm not even kidding.

## Use a Consistent Coding Style

Use [black](https://github.com/ambv/black) to make sure the code follows the style.

## Test your code modification

This custom component is based on [integration blueprint template](https://github.com/Wheemer/ha-iaqca).

It comes with development environment in a container, easy to launch
if you use Visual Studio Code. With this container you will have a stand alone
Home Assistant instance running and already configured with the included
[`configuration.yaml`](./config/configuration.yaml)
file.

## License

By contributing, you agree that your contributions will be licensed under its MIT License.
## Test dependency compatibility

Tests use the Core-maintained `pytest-homeassistant` fixtures, pinned with their
matching Home Assistant version. They do not pin release tooling such as PyGithub,
so development requirements can be installed and tested together without silently
downgrading the test environment. CI installs `requirements-dev.txt` and runs
`pip check` as well as the complete test suite.

The current fixtures still patch
`habluetooth.util.recover_adapter`, which habluetooth 10 removed. Test requirements
temporarily limit habluetooth to `<10`. Remove that bound once the fixture package
supports the new API and the complete test suite passes. This is test-only; it
does not constrain the integration's runtime dependencies or live installations.

The unused `respx` pytest plugin is disabled explicitly. Otherwise plugin load
order can import legacy httpx before Core installs its httpx2 alias, aborting test
startup. This does not disable any tests or fixtures used by this integration.
