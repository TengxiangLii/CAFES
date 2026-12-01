from __future__ import annotations

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / 'plugins' / 'pyscf-agent'


class ClaudePluginManifestTests(unittest.TestCase):
    def test_manifest_declares_single_local_server(self):
        manifest = json.loads((PLUGIN / '.claude-plugin' / 'plugin.json').read_text())
        self.assertEqual(manifest['name'], 'pyscf-agent')
        servers = manifest['mcpServers']
        self.assertEqual(set(servers), {'cafes'})
        self.assertEqual(servers['cafes']['command'], '${CLAUDE_PLUGIN_ROOT}/scripts/start-mcp.sh')
        self.assertNotIn('env', servers['cafes'])

    def test_marketplace_points_at_plugin(self):
        market = json.loads((ROOT / '.claude-plugin' / 'marketplace.json').read_text())
        self.assertEqual(market['name'], 'cafes')
        self.assertEqual(len(market['plugins']), 1)
        self.assertEqual(market['plugins'][0]['name'], 'pyscf-agent')
        self.assertEqual(market['plugins'][0]['source'], './plugins/pyscf-agent')

    def test_codex_layout_untouched(self):
        codex = json.loads((PLUGIN / '.codex-mcp.json').read_text())
        self.assertEqual(set(codex['mcpServers']), {'pyscf-agent'})


if __name__ == '__main__':
    unittest.main()
