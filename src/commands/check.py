from rich.console import Console
from src.graph.graph_builder import GraphBuilder
from src.graph.cycle_detection import CycleDetector


class CheckCommand:
    """depsolve check <package>: cek circular dependency dari satu package (DFS)."""

    def __init__(self):
        self.builder = GraphBuilder()
        self.console = Console()

    def run(self, package_name):
        adj_list = self.builder.build_adjacency_list()

        if package_name not in adj_list:
            self.console.print(f"[bold red]❌ Error:[/bold red] Paket '{package_name}' tidak terdaftar di repository.")
            return False

        cycle = CycleDetector(adj_list).find_cycle(start=package_name)

        if cycle:
            self.console.print(f"[bold red]❌ Circular dependency terdeteksi![/bold red]")
            self.console.print("   " + " → ".join(cycle))
            return False

        self.console.print(f"[bold green]✅ '{package_name}' aman:[/bold green] tidak ada circular dependency.")
        return True
