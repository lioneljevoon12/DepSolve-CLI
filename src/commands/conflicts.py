from rich.console import Console
from src.database.connection import SessionLocal
from src.models.package import Package
from src.models.dependency import Dependency
from src.models.installed_package import InstalledPackage
from src.resolver.conflict_detector import find_conflicts


class ConflictsCommand:
    """depsolve conflicts: cek konflik versi / dependency hilang pada paket terinstal."""

    def __init__(self):
        self.console = Console()

    def run(self):
        db = SessionLocal()
        try:
            packages = {
                p.id: {"name": p.name, "version": p.version}
                for p in db.query(Package).all()
            }
            dependencies = [
                (d.package_id, d.dependency_id, d.min_version)
                for d in db.query(Dependency).all()
            ]
            installed_ids = {r[0] for r in db.query(InstalledPackage.package_id).all()}
        finally:
            db.close()

        conflicts = find_conflicts(packages, dependencies, installed_ids)

        if not conflicts:
            self.console.print("[bold green]✅ Tidak ada konflik pada paket terinstal.[/bold green]")
            return True

        for c in conflicts:
            if c["type"] == "version":
                self.console.print(
                    f"[bold yellow][!][/bold yellow] Conflict detected: {c['package']} requires "
                    f"{c['dependency']}{c['required']}, but {c['dependency']}=={c['installed']} is installed."
                )
            else:
                self.console.print(
                    f"[bold yellow][!][/bold yellow] Missing dependency: {c['package']} requires "
                    f"{c['dependency']}{c['required']}, but it is not installed."
                )
        return False
