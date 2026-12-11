from src.resolver.version_validator import VersionValidator


def find_conflicts(packages, dependencies, installed_ids):
    """
    Mendeteksi konflik pada paket yang SUDAH terinstal.

    packages     : {package_id: {"name": str, "version": str}}
    dependencies : iterable of (package_id, dependency_id, min_version)
    installed_ids: set of package_id yang terinstal

    Mengembalikan list dict:
      {"type": "version", "package", "dependency", "required", "installed"}
      {"type": "missing", "package", "dependency", "required"}
    """
    conflicts = []

    for pkg_id, dep_id, min_version in dependencies:
        if pkg_id not in installed_ids:
            continue  # hanya paket terinstal yang dipersoalkan

        parent = packages.get(pkg_id)
        child = packages.get(dep_id)
        if not parent or not child:
            continue

        if dep_id not in installed_ids:
            conflicts.append({
                "type": "missing",
                "package": parent["name"],
                "dependency": child["name"],
                "required": min_version,
            })
        elif not VersionValidator.is_compatible(child["version"], min_version):
            conflicts.append({
                "type": "version",
                "package": parent["name"],
                "dependency": child["name"],
                "required": min_version,
                "installed": child["version"],
            })

    return conflicts
