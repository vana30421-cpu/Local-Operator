from __future__ import annotations
from dataclasses import dataclass, field

@dataclass(frozen=True)
class SkillManifest:
    name: str
    description: str
    capabilities: tuple[str, ...] = ()
    requires_approval: bool = True

@dataclass
class SkillRegistry:
    _skills: dict[str, SkillManifest] = field(default_factory=dict)
    def register(self, manifest: SkillManifest):
        if manifest.name in self._skills:
            raise ValueError(f"Skill already registered: {manifest.name}")
        self._skills[manifest.name] = manifest
    def list(self) -> list[SkillManifest]:
        return sorted(self._skills.values(), key=lambda item: item.name)
