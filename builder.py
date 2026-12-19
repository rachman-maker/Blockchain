# -*- coding: utf-8 -*-
import os
import sys

from module_head import HTML_HEAD
from module_nav_modals import NAV_MODALS_HTML
from module_js_state import JS_STATE
from module_js_helpers import JS_HELPERS
from module_views_landing import VIEWS_LANDING
from module_views_admin import VIEWS_ADMIN
from module_views_student import VIEWS_STUDENT
from module_views_audit_docs import VIEWS_AUDIT_DOCS
from module_views_ai import VIEWS_AI

INIT_SCRIPT = """
  // App Bootstrap (Phantom-Only + Realtime Sync)
  document.addEventListener('DOMContentLoaded', () => {
    onRoleChange('admin');
    renderSidebarNav();
    navigate('landing');
    startSlotTicker();
    checkDevnetRpcHealth(false);
    initRealtimeSync();
    tryEagerPhantomConnect(true);
    if (window.lucide) {
      lucide.createIcons();
    }
  });
"""

full_html = f"""{HTML_HEAD}
<body class="min-h-screen flex flex-col font-sans text-slate-800 antialiased selection:bg-brand-500 selection:text-white bg-slate-50 relative">
{NAV_MODALS_HTML}

<script>
{JS_STATE}
{JS_HELPERS}
{VIEWS_LANDING}
{VIEWS_ADMIN}
{VIEWS_STUDENT}
{VIEWS_AUDIT_DOCS}
{VIEWS_AI}
{INIT_SCRIPT}
</script>
</body>
</html>
"""

target_path = os.path.join(os.path.dirname(__file__), 'index.html')
with open(target_path, 'w', encoding='utf-8') as f:
    f.write(full_html)

print(f"SUCCESS: Successfully generated {target_path} (size: {len(full_html)} bytes, {len(full_html.splitlines())} lines)")
