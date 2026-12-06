"""Demostración local de memoria táctica; no realiza escaneos."""
from typing import Dict, Optional


class TacticalMemory:
    """Recuerda patrones ya registrados durante esta ejecución."""

    def __init__(self) -> None:
        self._lessons: Dict[str, Dict[str, str]] = {}

    @staticmethod
    def make_key(pattern: str, component: str) -> str:
        """Crea una clave estable para deduplicar una observación."""
        return f"{component.strip().lower()}::{pattern.strip().lower()}"

    def seen(self, pattern: str, component: str) -> bool:
        key = self.make_key(pattern, component)
        return key in self._lessons

    def remember(self, pattern: str, component: str, lesson: str) -> None:
        key = self.make_key(pattern, component)
        self._lessons[key] = {"pattern": pattern, "lesson": lesson}

    def lesson(self, pattern: str, component: str) -> Optional[str]:
        entry = self._lessons.get(self.make_key(pattern, component))
        return entry["lesson"] if entry else None


if __name__ == "__main__":
    memory = TacticalMemory()
    pattern = "unhandled-500-exception"
    component = "demo-service"
    if not memory.seen(pattern, component):
        memory.remember(pattern, component, "Revisado en una ejecución anterior.")
    print("¿Patrón ya registrado?", memory.seen(pattern, component))
    print("Lección:", memory.lesson(pattern, component))
