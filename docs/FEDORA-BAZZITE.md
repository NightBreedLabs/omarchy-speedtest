# Install omarchy-speedtest on Fedora or Bazzite

- Run `omarchy-speedtest` directly from a terminal. The Fedora RPM installs it in `/usr/bin`. The Omarchy launcher and speed test panel are distributed separately.

## Fedora RPM

- Build on x86_64 or aarch64 with Fedora packages that provide Go 1.27.0 or newer. Fedora 45 is one option. The spec builds from the tagged source named in `Source0` and runs the Go tests using a local stand-in server. [Fedora Go packages](https://packages.fedoraproject.org/pkgs/golang/golang/)
- From the root of this checkout, install the build tools and download the source archive listed in the spec. A temporary build directory keeps this build's outputs together.

  ```bash
  sudo dnf install rpm-build rpmdevtools redhat-rpm-config 'golang >= 1.27.0'
  spec=packaging/fedora/omarchy-speedtest.spec
  rpm_topdir=$(mktemp -d)
  mkdir -p "$rpm_topdir/SOURCES"
  spectool -g -C "$rpm_topdir/SOURCES" "$spec"
  rpmbuild -ba --define "_topdir $rpm_topdir" "$spec"
  ```

- Install the binary RPM from the same shell. Use the same command to install a later build with a higher version or release. Remove the package with `sudo dnf remove omarchy-speedtest`.

  ```bash
  sudo dnf install "$rpm_topdir/RPMS/$(uname -m)"/omarchy-speedtest-[0-9]*.rpm
  omarchy-speedtest --version
  ```

## Bazzite with a Fedora Distrobox

- From a Bazzite terminal, create and enter a Fedora 45 container with access to the checkout in your home directory. [Bazzite Distrobox guide](https://docs.bazzite.gg/Installing_and_Managing_Software/Distrobox/)

  ```bash
  distrobox create --name speedtest-fedora --image registry.fedoraproject.org/fedora:45
  distrobox enter speedtest-fedora
  ```

- Inside the container, go to the checkout and follow the Fedora RPM steps above. After leaving the container, run the installed CLI from Bazzite with `distrobox enter speedtest-fedora -- omarchy-speedtest down --json`. This runs the speed test in the container. To uninstall the RPM, enter the container again and run `sudo dnf remove omarchy-speedtest` there.

## Bazzite user-local install

- Download the Linux archive from the upstream release. Choose `linux_amd64.tar.gz` on x86_64 or `linux_arm64.tar.gz` on aarch64. Follow the verification instructions on the release page before extracting it. [Upstream releases](https://github.com/omacom/omarchy-speedtest/releases)
- Extract the archive into a temporary directory. From that directory, install the native executable into your home directory and check its version.

  ```bash
  install -Dm755 omarchy-speedtest "$HOME/.local/bin/omarchy-speedtest"
  "$HOME/.local/bin/omarchy-speedtest" --version
  ```

- Add `~/.local/bin` to your shell's `PATH` to run `omarchy-speedtest` by name, or use the full path above. Update by verifying and installing the newer binary the same way. Remove the executable with `rm "$HOME/.local/bin/omarchy-speedtest"`.

## Run a speed test

- Run `omarchy-speedtest down` for download speed or `omarchy-speedtest up --json` for an upload result as a single JSON record. Both connect to `speed.omarchy.org` by default. In Distrobox, run these commands inside the container or use the `distrobox enter` command above.
