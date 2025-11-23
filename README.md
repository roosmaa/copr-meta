This is a repository to build meta packages for pulling in various dependencies. It's main purpose is to keep the rpm-ostree layered packages more neatly organized.

Useful commands:

```bash
# To install tito, the main dependency for this repo:
$ toolbox run -- sudo dnf install tito
# To release a new version of a meta package, run:
$ cd meta-taudi-devel/ && toolbox run -- tito tag
```

This repository is connected to [cops:roosmaa/metas](https://copr.fedorainfracloud.org/coprs/roosmaa/metas/), new versions will be built automatically.
