from spack.package import *


class UnifyfsTools(Package):
    """Auxiliary commands using the UnifyFS API."""

    homepage = "https://github.com/tsukuba-hpcs/unifyfs-tools"
    git = "git@github.com:tsukuba-hpcs/unifyfs-tools.git"

    version(
        "0.1.1",
        commit="3163af31c3efe1eff2939a2ff52f91a442b60ed8",
    )

    version(
        "0.1.0",
        commit="2f49a93ab7a945843597514479b63825f4e76e98",
    )

    depends_on("c", type="build")
    depends_on("gmake", type="build")
    depends_on("unifyfs@2.0:", type=("build", "link", "run"))

    def install(self, spec, prefix):
        make("UNIFYFS_PREFIX={0}".format(spec["unifyfs"].prefix),
             "CC={0}".format(spack_cc))
        make("install", "PREFIX={0}".format(prefix))
