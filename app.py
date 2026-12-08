<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />

<script>
/* GitHub Pages does not support .htaccess — hide .html in the address bar */
(function () {
  try {
    var path = location.pathname || "";
    if (/\.html$/i.test(path) && path.toLowerCase() !== "/index.html") {
      var clean = path.replace(/\.html$/i, "");
      if (clean.length > 1 && clean.endsWith("/")) clean = clean.slice(0, -1);
      history.replaceState(null, "", clean + location.search + location.hash);
    }
  } catch (e) {}
})();
</script>

<title>Monkey Scout | Term Paper Generation & Academic Workspace</title>
<!-- Desktop layout on all devices: fixed layout width, browser scales to fit -->
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta property="og:image" content="https://i.postimg.cc/3xqH7Z6F/20261110-205017.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Merriweather:ital,wght@0,300;0,400;0,700;1,300&display=swap">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Merriweather:ital,wght@0,300;0,400;0,700;1,300&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Merriweather:ital,wght@0,300;0,400;0,700;1,300&display=swap" rel="stylesheet"></noscript>
<style>
:root {
  --bg: #070b14;
  --bg-glow: radial-gradient(1200px 600px at 10% -10%, rgba(99,102,241,0.18), transparent 55%),
             radial-gradient(900px 500px at 90% 0%, rgba(14,165,233,0.10), transparent 50%),
             radial-gradient(800px 400px at 50% 100%, rgba(79,70,229,0.08), transparent 45%);
  --sidebar: rgba(12, 18, 34, 0.92);
  --panel: rgba(15, 23, 42, 0.88);
  --card: #1a2336;
  --card-hover: #243049;
  --accent: #6366f1;
  --accent-hover: #4f46e5;
  --accent-soft: rgba(99, 102, 241, 0.14);
  --accent-gradient: linear-gradient(135deg, #818cf8 0%, #6366f1 45%, #4f46e5 100%);
  --text: #f1f5f9;
  --muted: #94a3b8;
  --border: rgba(148, 163, 184, 0.12);
  --soft-border: rgba(148, 163, 184, 0.06);
  --danger: #f87171;
  --success: #34d399;
  --sidebar-width: 268px;
  --topbar-height: 64px;
  --paper-bg: #ffffff;
  --paper-text: #1e293b;
  --shadow-soft: 0 20px 50px rgba(2, 6, 23, 0.45);
  --shadow-card: 0 12px 28px rgba(2, 6, 23, 0.28);
  --radius-sm: 10px;
  --radius-md: 14px;
  --radius-lg: 18px;
}

[data-theme="light"] {
  --bg: #eef2f7;
  --bg-glow: radial-gradient(1000px 500px at 0% 0%, rgba(99,102,241,0.10), transparent 50%),
             radial-gradient(800px 400px at 100% 0%, rgba(14,165,233,0.08), transparent 45%);
  --sidebar: rgba(255, 255, 255, 0.92);
  --panel: rgba(255, 255, 255, 0.96);
  --card: #ffffff;
  --card-hover: #f8fafc;
  --accent: #4f46e5;
  --accent-hover: #4338ca;
  --accent-soft: rgba(79, 70, 229, 0.10);
  --text: #0f172a;
  --muted: #64748b;
  --border: rgba(15, 23, 42, 0.08);
  --soft-border: rgba(15, 23, 42, 0.04);
  --paper-bg: #ffffff;
  --paper-text: #0f172a;
  --shadow-soft: 0 16px 36px rgba(15, 23, 42, 0.10);
  --shadow-card: 0 8px 20px rgba(15, 23, 42, 0.07);
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  -webkit-tap-highlight-color: transparent;
}

html { scroll-behavior: smooth; }

body {
  background: var(--bg);
  background-image: var(--bg-glow);
  background-attachment: fixed;
  color: var(--text);
  width: 100vw;
  height: 100vh;
  height: 100dvh;
  overflow: hidden;
  user-select: text;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

button, input, textarea { font: inherit; }
button { border: none; background: none; }
svg { display: block; }

::-webkit-scrollbar { width: 9px; height: 9px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.22);
  border-radius: 999px;
  border: 2px solid transparent;
  background-clip: padding-box;
}
::-webkit-scrollbar-thumb:hover { background: rgba(148, 163, 184, 0.38); background-clip: padding-box; }

.sidebar {
  position: fixed;
  inset: 0 auto 0 0;
  width: var(--sidebar-width);
  background: var(--sidebar);
  backdrop-filter: blur(18px) saturate(1.2);
  -webkit-backdrop-filter: blur(18px) saturate(1.2);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 22px 14px 16px;
  z-index: 1000;
  transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
  box-shadow: 8px 0 32px rgba(2, 6, 23, 0.25);
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 6px 10px 20px;
  font-weight: 800;
  font-size: 19px;
  letter-spacing: -0.04em;
  color: var(--text);
}

.logo-dot {
  width: 32px;
  height: 32px;
  border-radius: 10px;
  background: var(--accent-gradient);
  box-shadow: 0 10px 24px rgba(99, 102, 241, 0.45), inset 0 1px 0 rgba(255,255,255,0.25);
  position: relative;
}
.logo-dot::after {
  content: "";
  position: absolute;
  inset: 7px;
  border-radius: 5px;
  background: rgba(255,255,255,0.18);
}

.menu-section-title {
  margin: 10px 10px 12px;
  color: var(--muted);
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  font-weight: 700;
  opacity: 0.9;
}

.menu-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 11px 12px;
  margin-bottom: 5px;
  border: 1px solid transparent;
  border-radius: var(--radius-sm);
  color: var(--muted);
  cursor: pointer;
  transition: all 0.2s cubic-bezier(0.22, 1, 0.36, 1);
}
.menu-item:hover {
  color: var(--text);
  background: rgba(255,255,255,0.045);
  border-color: var(--soft-border);
  transform: translateX(2px);
}
.menu-item.active {
  color: var(--text);
  background: var(--accent-soft);
  border-color: rgba(99, 102, 241, 0.28);
  box-shadow: 0 0 0 1px rgba(99, 102, 241, 0.08);
}

.menu-left {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 500;
  font-size: 13.5px;
}
.menu-left svg {
  width: 16px; height: 16px;
  stroke: currentColor; fill: none; stroke-width: 2;
}

.submenu {
  display: none;
  margin: 2px 0 8px;
  padding-left: 8px;
  max-height: 260px;
  overflow-y: auto;
}
.submenu.show { display: block; }

.submenu-item {
  padding: 9px 12px;
  border-radius: 8px;
  color: var(--muted);
  font-size: 13px;
  cursor: pointer;
  transition: all 0.15s ease;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.submenu-item:hover {
  background: rgba(255,255,255,0.04);
  color: var(--text);
  transform: translateX(2px);
}

.sidebar-bottom {
  margin-top: auto;
  padding-top: 14px;
  border-top: 1px solid var(--border);
}

.profile-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 10px;
  border-radius: 12px;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background 0.18s ease, transform 0.18s ease, border-color 0.18s ease;
}
.profile-box:hover {
  background: rgba(255,255,255,0.04);
  border-color: var(--soft-border);
  transform: translateY(-1px);
}

.profile-avatar {
  width: 38px;
  height: 38px;
  border-radius: 11px;
  background: var(--accent-gradient);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  color: white;
  font-size: 14px;
  box-shadow: 0 8px 18px rgba(99, 102, 241, 0.32), inset 0 1px 0 rgba(255,255,255,0.2);
}

.profile-info { overflow: hidden; }
.profile-info .name {
  font-size: 13.5px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.profile-info .email {
  font-size: 11.4px;
  color: var(--muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.main {
  margin-left: var(--sidebar-width);
  width: calc(100% - var(--sidebar-width));
  height: 100vh;
  height: 100dvh;
  display: flex;
  flex-direction: column;
  transition: margin-left 0.28s ease;
}

.topbar {
  height: var(--topbar-height);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 26px;
  border-bottom: 1px solid var(--border);
  background: rgba(7, 11, 20, 0.72);
  backdrop-filter: blur(16px) saturate(1.15);
  -webkit-backdrop-filter: blur(16px) saturate(1.15);
  position: relative;
  z-index: 20;
}

.topbar .heading {
  font-size: 15px;
  font-weight: 650;
  letter-spacing: -0.02em;
  color: var(--text);
  background: linear-gradient(90deg, #f8fafc 0%, #c7d2fe 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
[data-theme="light"] .topbar {
  background: rgba(255,255,255,0.78);
}
[data-theme="light"] .topbar .heading {
  background: none;
  color: var(--text);
  -webkit-background-clip: unset;
  background-clip: unset;
}

.top-actions { position: relative; }

.dots-btn {
  width: 38px; height: 38px;
  border-radius: 11px;
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.035);
  color: var(--text);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background 0.18s ease, transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
.dots-btn:hover {
  background: rgba(255,255,255,0.07);
  border-color: rgba(148,163,184,0.22);
  transform: translateY(-1px);
  box-shadow: 0 6px 14px rgba(2,6,23,0.2);
}
.dots-btn svg { width: 18px; height: 18px; }

.nav-toggle { display: none; }

.dropdown-menu {
  position: absolute;
  right: 0;
  top: 46px;
  min-width: 180px;
  background: var(--sidebar);
  border: 1px solid var(--border);
  border-radius: 12px;
  box-shadow: var(--shadow-soft);
  opacity: 0;
  visibility: hidden;
  transform: translateY(-8px);
  transition: all 0.2s ease;
  overflow: hidden;
  z-index: 1000;
}
.dropdown-menu.show {
  opacity: 1;
  visibility: visible;
  transform: translateY(0);
}
.dropdown-menu div {
  padding: 11px 14px;
  font-size: 13px;
  color: var(--text);
  cursor: pointer;
  transition: background 0.15s ease;
}
.dropdown-menu div:hover { background: rgba(255,255,255,0.05); }
.dropdown-menu .danger { color: var(--danger); }

.chat-area {
  flex: 1;
  overflow-y: auto;
  padding: 28px 24px 30px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  width: 100%;
  scroll-behavior: smooth;
  background: transparent;
}

.chat-msg {
  max-width: 860px;
  width: 100%;
  margin: 0 auto;
  position: relative;
  animation: fadeIn 0.28s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.chat-msg.user {
  align-self: flex-end;
  background: var(--accent-gradient);
  color: white;
  border-radius: 14px 14px 14px 4px;
  padding: 14px 18px;
  line-height: 1.55;
  font-size: 14.5px;
  box-shadow: 0 10px 20px rgba(79, 70, 229, 0.18);
}

.chat-msg.ai-normal {
  background: rgba(255,255,255,0.02);
  border: 1px solid var(--border);
  border-radius: 14px 14px 4px 14px;
  padding: 16px 18px;
  color: var(--text);
  font-size: 14.5px;
  line-height: 1.65;
  box-shadow: var(--shadow-card);
}

/* LOADING ANIMATION */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding: 32px 24px;
  background: rgba(255,255,255,0.02);
  border: 1px solid var(--border);
  border-radius: 14px;
}

.dot-loader {
  display: flex;
  gap: 10px;
  justify-content: center;
  align-items: center;
}

.dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--accent);
  animation: bounce 1.4s infinite ease-in-out;
}

.dot:nth-child(1) {
  animation-delay: -0.32s;
}

.dot:nth-child(2) {
  animation-delay: -0.16s;
}

.dot:nth-child(3) {
  animation-delay: 0s;
}

@keyframes bounce {
  0%, 80%, 100% { 
    transform: scale(0.8);
    opacity: 0.4;
  }
  40% { 
    transform: scale(1);
    opacity: 1;
  }
}

.loading-text {
  font-size: 14px;
  color: var(--muted);
  font-weight: 500;
  letter-spacing: 0.5px;
}

/* A4 PAPER STYLES */
.document-container {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 0;
}

.document-stats {
  max-width: 860px;
  width: 100%;
  margin: 0 auto 12px;
  padding: 12px 16px;
  background: linear-gradient(180deg, rgba(255,255,255,0.04), rgba(255,255,255,0.015));
  border: 1px solid var(--border);
  border-radius: 12px;
  font-size: 12px;
  color: var(--muted);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 550;
  letter-spacing: 0.01em;
}

.pages-container {
  max-width: 860px;
  width: 100%;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.a4-page {
  position: relative;
  width: 100%;
  min-height: 1056px;
  background: var(--paper-bg);
  color: var(--paper-text);
  padding: 70px 80px;
  box-shadow:
    0 1px 0 rgba(255,255,255,0.6) inset,
    0 24px 48px rgba(2, 6, 23, 0.22),
    0 8px 16px rgba(2, 6, 23, 0.12);
  border-radius: 4px;
  border: 1px solid rgba(15, 23, 42, 0.06);
  font-family: 'Merriweather', Georgia, serif;
  line-height: 1.82;
  font-size: 15px;
  word-wrap: break-word;
  page-break-after: always;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.a4-page:hover {
  box-shadow:
    0 1px 0 rgba(255,255,255,0.7) inset,
    0 28px 56px rgba(2, 6, 23, 0.28),
    0 10px 20px rgba(2, 6, 23, 0.14);
}

.a4-page::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(15, 23, 42, 0.015), transparent 18%, transparent 82%, rgba(15, 23, 42, 0.02));
  pointer-events: none;
  border-radius: inherit;
}

.page-number {
  position: absolute;
  top: auto;
  bottom: 18px;
  right: 24px;
  background: rgba(15, 23, 42, 0.05);
  color: #475569;
  font-family: 'Inter', sans-serif;
  font-weight: 700;
  font-size: 12px;
  letter-spacing: 0.02em;
  padding: 5px 11px;
  border-radius: 999px;
  border: 1px solid rgba(15, 23, 42, 0.07);
  box-shadow: 0 4px 10px rgba(2, 6, 23, 0.06);
  z-index: 3;
}

.a4-content {
  position: relative;
  z-index: 1;
  text-align: justify;
}
.a4-page.preliminary-page .a4-content h1,
.a4-page.preliminary-page .a4-content h2,
.a4-page.preliminary-page .a4-content h3 {
  text-align: center;
  font-weight: 800;
}
.a4-page.preliminary-page .a4-content p { text-align: justify; }
.a4-page.preliminary-page .a4-content .cover-title,
.a4-page.preliminary-page .a4-content h1:first-child { text-align: center; font-weight: 800; }
.a4-page .a4-content h1, .a4-page .a4-content h2, .a4-page .a4-content h3 { break-after: avoid; page-break-after: avoid; break-inside: avoid; page-break-inside: avoid; }
.a4-content p, .a4-content li { break-inside: avoid; page-break-inside: avoid; }

.a4-footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 20px 80px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 11px;
  color: #94a3b8;
  font-family: 'Inter', sans-serif;
  font-weight: 500;
  border-top: 1px solid rgba(15, 23, 42, 0.05);
}

.a4-content h1 {
  font-family: 'Inter', sans-serif;
  font-size: 28px;
  font-weight: 800;
  margin: 0 0 24px 0;
  color: #0f172a;
  text-align: center;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 16px;
  letter-spacing: -0.02em;
  line-height: 1.3;
}

.a4-content h2 {
  font-family: 'Inter', sans-serif;
  font-size: 19px;
  font-weight: 700;
  margin: 28px 0 14px 0;
  color: #0f172a;
  border-left: 0;
  padding-left: 0;
  letter-spacing: -0.01em;
}

.a4-content h3 {
  font-family: 'Inter', sans-serif;
  font-size: 16px;
  font-weight: 700;
  margin: 20px 0 10px 0;
  color: #1e293b;
  letter-spacing: -0.01em;
}

.a4-content p {
  margin-bottom: 14px;
  text-align: justify;
  color: #334155;
  line-height: 1.82;
}

.a4-content ul, .a4-content ol {
  margin: 14px 0 14px 28px;
  color: #334155;
}

.a4-content li {
  margin-bottom: 8px;
  line-height: 1.7;
}

.a4-content strong {
  font-weight: 700;
  color: #0f172a;
}

.a4-content em {
  font-style: italic;
  color: #475569;
}

.a4-content code {
  font-family: 'JetBrains Mono', monospace;
  background: #f1f5f9;
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 13px;
  color: #0f172a;
}

.a4-content blockquote {
  border-left: 4px solid #cbd5e1;
  padding-left: 14px;
  margin: 14px 0;
  color: #475569;
  font-style: italic;
}

/* Academic tables (from markdown pipe tables) */
.a4-content .tp-table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 18px 0 22px;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
  background: #fff;
  -webkit-overflow-scrolling: touch;
  break-inside: avoid;
  page-break-inside: avoid;
}
.a4-content table.tp-table,
.a4-content table {
  width: 100%;
  border-collapse: collapse;
  border-spacing: 0;
  font-family: 'Inter', system-ui, sans-serif;
  font-size: 12.5px;
  line-height: 1.45;
  color: #1e293b;
  table-layout: auto;
}
.a4-content table.tp-table thead th,
.a4-content table thead th {
  background: #f1f5f9;
  color: #0f172a;
  font-weight: 700;
  text-align: left;
  padding: 10px 12px;
  border-bottom: 2px solid #cbd5e1;
  white-space: nowrap;
  vertical-align: bottom;
}
.a4-content table.tp-table tbody td,
.a4-content table tbody td,
.a4-content table.tp-table td,
.a4-content table td {
  padding: 8px 12px;
  border-bottom: 1px solid #e2e8f0;
  vertical-align: top;
  text-align: left;
  word-break: break-word;
}
.a4-content table.tp-table tbody tr:nth-child(even) td,
.a4-content table tbody tr:nth-child(even) td {
  background: #f8fafc;
}
.a4-content table.tp-table tbody tr:last-child td,
.a4-content table tbody tr:last-child td {
  border-bottom: none;
}
.a4-content table.tp-table tbody tr:hover td,
.a4-content table tbody tr:hover td {
  background: #eef2ff;
}
@media print {
  .a4-content .tp-table-wrap { overflow: visible; border: 1px solid #cbd5e1; }
  .a4-content table.tp-table tbody tr:hover td { background: transparent; }
}


.chat-actions {
  max-width: 860px;
  width: 100%;
  margin: 0 auto;
  display: none;
  justify-content: flex-end;
  padding: 0 0 6px;
}

.copy-latest-btn {
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.03);
  color: var(--text);
  border-radius: 10px;
  padding: 9px 14px;
  font-size: 12.5px;
  font-weight: 600;
  letter-spacing: 0.01em;
  cursor: pointer;
  transition: all 0.15s ease;
  box-shadow: var(--shadow-card);
}
.copy-latest-btn:hover {
  background: rgba(255,255,255,0.06);
  transform: translateY(-1px);
}
.copy-latest-btn:active {
  transform: translateY(0);
}

.input-container {
  padding: 16px 24px 24px;
  background: var(--bg);
  border-top: 1px solid var(--border);
  flex-shrink: 0;
}

.input-bar {
  display: flex;
  align-items: flex-end;
  gap: 12px;
  max-width: 860px;
  margin: 0 auto;
  background: rgba(15, 23, 42, 0.55);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 11px 12px 11px 16px;
  box-shadow: var(--shadow-card), 0 0 0 1px rgba(255,255,255,0.02) inset;
  transition: border-color 0.22s ease, box-shadow 0.22s ease, transform 0.22s ease, background 0.22s ease;
}
.input-bar:focus-within {
  border-color: rgba(129, 140, 248, 0.65);
  background: rgba(15, 23, 42, 0.72);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.16), 0 14px 28px rgba(2, 6, 23, 0.35);
  transform: translateY(-1px);
}
[data-theme="light"] .input-bar {
  background: rgba(255,255,255,0.9);
}
[data-theme="light"] .input-bar:focus-within {
  background: #fff;
}

.input {
  flex: 1;
  background: transparent;
  border: none;
  resize: none;
  outline: none;
  color: var(--text);
  font-size: 14.5px;
  line-height: 1.55;
  min-height: 22px;
  max-height: 160px;
  padding: 5px 0;
}
.input::placeholder { color: var(--muted); }

.action-buttons {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-icon {
  width: 42px; height: 42px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--accent-gradient);
  color: white;
  cursor: pointer;
  box-shadow: 0 12px 22px rgba(99, 102, 241, 0.32), inset 0 1px 0 rgba(255,255,255,0.2);
  transition: transform 0.18s ease, opacity 0.15s ease, box-shadow 0.18s ease;
}
.btn-icon:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 28px rgba(99, 102, 241, 0.42), inset 0 1px 0 rgba(255,255,255,0.25);
}
.btn-icon:active { transform: translateY(0) scale(0.97); }
.btn-icon:disabled { cursor: not-allowed; opacity: 0.5; box-shadow: none; }
.btn-icon.recording {
  background: var(--danger);
  animation: pulse 1.2s infinite;
}
@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.04); }
}

.btn-icon svg {
  width: 18px; height: 18px;
  stroke: currentColor; fill: none; stroke-width: 2;
}

.welcome-placeholder {
  margin: auto;
  max-width: 520px;
  background: linear-gradient(160deg, rgba(99,102,241,0.10), rgba(15,23,42,0.4) 40%, rgba(15,23,42,0.25));
  border: 1px solid var(--border);
  border-radius: 22px;
  padding: 36px 28px;
  text-align: center;
  color: var(--muted);
  box-shadow: var(--shadow-card), 0 0 0 1px rgba(255,255,255,0.03) inset;
  line-height: 1.75;
  position: relative;
  overflow: hidden;
}
.welcome-placeholder::before {
  content: "";
  position: absolute;
  top: -40%;
  left: 50%;
  width: 280px;
  height: 280px;
  transform: translateX(-50%);
  background: radial-gradient(circle, rgba(99,102,241,0.22), transparent 70%);
  pointer-events: none;
}
.welcome-placeholder h2 {
  font-size: 23px;
  font-weight: 800;
  color: var(--text);
  margin-bottom: 12px;
  letter-spacing: -0.035em;
  position: relative;
}

.input-hint {
  max-width: 860px;
  margin: 7px auto 0;
  padding-right: 4px;
  color: var(--muted);
  font-size: 11px;
  text-align: right;
}
.input-hint b { color: var(--text); }

.overlay {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(2, 6, 23, 0.42);
  backdrop-filter: blur(4px);
  z-index: 900;
  opacity: 0;
  transition: opacity 0.3s ease;
}
.overlay.show {
  display: block;
  opacity: 1;
}

.ai-fab {
  position: fixed;
  right: 24px;
  bottom: 22px;
  width: 58px;
  height: 58px;
  border-radius: 50%;
  background: var(--accent-gradient);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 16px 36px rgba(99, 102, 241, 0.42), 0 0 0 4px rgba(99,102,241,0.12), inset 0 1px 0 rgba(255,255,255,0.25);
  cursor: grab;
  z-index: 2000;
  transition: transform 0.22s cubic-bezier(0.22,1,0.36,1), box-shadow 0.22s ease;
}
.ai-fab:hover {
  transform: translateY(-3px) scale(1.03);
  box-shadow: 0 22px 42px rgba(99, 102, 241, 0.5), 0 0 0 5px rgba(99,102,241,0.16), inset 0 1px 0 rgba(255,255,255,0.3);
}
.ai-fab:active { cursor: grabbing; transform: scale(0.96); }
.ai-fab svg {
  width: 24px; height: 24px;
  fill: white;
}

.ai-chat-window {
  position: fixed;
  right: 24px;
  bottom: 120px;
  width: 392px;
  height: 540px;
  background: rgba(15, 23, 42, 0.96);
  border: 1px solid var(--border);
  border-radius: 18px;
  box-shadow: 0 22px 60px rgba(2, 6, 23, 0.62);
  backdrop-filter: blur(12px);
  display: none;
  flex-direction: column;
  overflow: hidden;
  z-index: 2001;
  transition: bottom 0.18s ease, left 0.12s ease, top 0.12s ease;
}
.ai-chat-window.show { display: flex; animation: popIn 0.22s ease; }
@keyframes popIn {
  from { opacity: 0; transform: scale(0.96) translateY(8px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}

.ai-chat-header {
  padding: 14px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border);
  cursor: move;
  background: rgba(255,255,255,0.02);
  flex-shrink: 0;
}
.ai-chat-header .title {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  font-weight: 600;
  letter-spacing: -0.01em;
}
.ai-chat-header .title .dot {
  width: 18px; height: 18px; border-radius: 5px;
  background: var(--accent-gradient);
}

.ai-chat-header .controls {
  display: flex;
  align-items: center;
  gap: 6px;
}
.ai-chat-header .controls button {
  width: 26px; height: 26px;
  border-radius: 7px;
  background: rgba(255,255,255,0.04);
  color: var(--muted);
  font-size: 16px;
  line-height: 1;
  cursor: pointer;
  transition: all 0.15s ease;
}
.ai-chat-header .controls button:hover {
  background: rgba(255,255,255,0.08);
  color: var(--text);
}

.ai-chat-body {
  flex: 1;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 16px;
  background: linear-gradient(180deg, rgba(15, 23, 42, 0.92), rgba(15, 23, 42, 0.98));
}
.ai-chat-msg {
  max-width: 84%;
  padding: 10px 12px;
  font-size: 13.5px;
  line-height: 1.55;
  border-radius: 12px;
  word-break: break-word;
}
.ai-chat-msg.user {
  align-self: flex-end;
  background: var(--accent-gradient);
  color: white;
  border-bottom-right-radius: 4px;
}
.ai-chat-msg.ai {
  align-self: flex-start;
  background: rgba(255,255,255,0.03);
  color: var(--text);
  border: 1px solid var(--border);
  border-bottom-left-radius: 4px;
}

.ai-chat-input {
  display: flex;
  align-items: center;
  gap: 8px;
  border-top: 1px solid var(--border);
  padding: 12px;
  background: rgba(0,0,0,0.12);
}
.ai-chat-input input {
  flex: 1;
  background: rgba(15, 23, 42, 0.76);
  border: 1px solid var(--border);
  border-radius: 10px;
  color: var(--text);
  padding: 10px 12px;
  outline: none;
  font-size: 13px;
}
.ai-chat-input input:focus {
  border-color: rgba(99, 102, 241, 0.8);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.12);
}
.ai-chat-input button {
  width: 40px; height: 40px;
  border-radius: 10px;
  background: var(--accent-gradient);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}
.ai-chat-input button svg {
  width: 16px; height: 16px;
  stroke: currentColor; fill: none; stroke-width: 2;
}

@media (max-width: 900px) {
  .sidebar {
    transform: translateX(-100%);
  }
  .sidebar.open { transform: translateX(0); }
  .main {
    width: 100%;
    margin-left: 0;
  }
  .nav-toggle { display: flex; }
  .topbar { padding: 0 16px; }
  .chat-area { padding: 16px; }
  .a4-page { padding: 40px 24px; min-height: auto; }
  .input-container { padding: 12px 16px 16px; }
  .overlay.show { display: block; opacity: 1; }
  .ai-chat-window {
    width: min(86vw, 380px);
    height: 500px;
    right: 14px;
    bottom: 120px;
  }
}

@media (max-width: 520px) {
  .topbar .heading { font-size: 14px; }
  .welcome-placeholder { padding: 22px 18px; }
  .input-hint { text-align: left; padding-right: 0; }
}

@media print {
  body { background: white; }
  .sidebar, .topbar, .input-container, .chat-actions, .ai-fab, .ai-chat-window { display: none !important; }
  .main { margin-left: 0; width: 100%; }
  .chat-area { padding: 0; overflow: visible; }
  .a4-page { box-shadow: none; border: none; margin: 0; padding: 70px 80px; }
  .page-number {
    background: transparent;
    color: #6b7280;
    border: none;
    box-shadow: none;
  }
}

/* Prompt Builder / TOC view styles */
.prompt-toc-shell {
  width: min(1120px, 100%);
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.prompt-toc-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 16px 18px;
  background: rgba(255,255,255,0.02);
  border: 1px solid var(--border);
  border-radius: 14px;
  box-shadow: var(--shadow-card);
}

.prompt-toc-kicker {
  font-size: 11px;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.13em;
  font-weight: 700;
  margin-bottom: 6px;
}

.prompt-toc-header h2 {
  font-size: clamp(20px, 2vw, 28px);
  letter-spacing: -0.03em;
  color: var(--text);
}

.prompt-toc-switch {
  min-height: 42px;
  padding: 10px 16px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.04);
  color: var(--text);
  cursor: pointer;
  font-weight: 600;
  font-size: 13px;
  white-space: nowrap;
  transition: transform 0.15s ease, background 0.15s ease;
}
.prompt-toc-switch:hover {
  transform: translateY(-1px);
  background: rgba(255,255,255,0.07);
}
.prompt-toc-switch.primary {
  background: var(--accent-gradient);
  border-color: transparent;
  box-shadow: 0 12px 22px rgba(79, 70, 229, 0.18);
}

.prompt-builder-panel,
.prompt-toc-panel,
.ai-message-board {
  background: rgba(255,255,255,0.02);
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: var(--shadow-card);
  overflow: hidden;
}

.prompt-builder-panel { padding: 18px; }

.prompt-builder-form {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
.prompt-builder-form .full {
  grid-column: 1 / -1;
}
.form-field {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 0;
}
.form-field label {
  font-size: 12px;
  color: #3d5a4c;
  font-weight: 600;
}
.form-field input,
.form-field select,
.form-field textarea {
  width: 100%;
  background: rgba(2,6,23,0.18);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 11px 12px;
  outline: none;
  color: var(--text);
  font-size: 13px;
}
.form-field textarea {
  min-height: 82px;
  resize: vertical;
}
.form-field input:focus,
.form-field select:focus,
.form-field textarea:focus {
  border-color: rgba(99,102,241,0.8);
  box-shadow: 0 0 0 3px rgba(99,102,241,0.12);
}

.checkbox-row {
  display: flex;
  flex-wrap: wrap;
  gap: 12px 16px;
  padding-top: 4px;
}
.checkbox-row label {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text);
  font-size: 12px;
  font-weight: 500;
}
.checkbox-row input {
  accent-color: var(--accent);
}

.form-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  margin-top: 8px;
}
.primary-btn, .secondary-btn, .subtle-btn, .code-btn {
  min-height: 42px;
  padding: 10px 16px;
  border-radius: 10px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 700;
  transition: transform 0.15s ease, opacity 0.15s ease;
}
.primary-btn:hover, .secondary-btn:hover, .subtle-btn:hover, .code-btn:hover {
  transform: translateY(-1px);
}
.primary-btn {
  background: var(--accent-gradient);
  color: white;
  border: 1px solid transparent;
  box-shadow: 0 10px 20px rgba(99,102,241,0.28), inset 0 1px 0 rgba(255,255,255,0.18);
}
.primary-btn:hover { box-shadow: 0 14px 26px rgba(99,102,241,0.36), inset 0 1px 0 rgba(255,255,255,0.22); }
.secondary-btn {
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.04);
  color: var(--text);
}
.secondary-btn:hover { background: rgba(255,255,255,0.07); }
.subtle-btn, .code-btn {
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.02);
  color: var(--text);
}
.primary-btn:disabled, .secondary-btn:disabled, .subtle-btn:disabled, .code-btn:disabled {
  opacity: 0.6;
  cursor: wait;
}

.status-box {
  margin-top: 12px;
  font-size: 12px;
  color: var(--muted);
  min-height: 18px;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}
.status-box.success {
  color: #a7f3d0;
}
.status-box.error {
  color: #fca5a5;
}

.prompt-toc-panel {
  padding: 18px;
}
.toc-form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.toc-label {
  font-size: 12px;
  color: #3d5a4c;
  font-weight: 600;
}
.toc-input {
  width: 100%;
  min-height: 48px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: rgba(2,6,23,0.18);
  color: var(--text);
  padding: 12px 14px;
  font-size: 14px;
  letter-spacing: 0.12em;
  outline: none;
}
.toc-input:focus {
  border-color: rgba(99,102,241,0.8);
  box-shadow: 0 0 0 3px rgba(99,102,241,0.12);
}

.ai-message-board { padding: 18px; }

.ai-message {
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 18px;
  color: #17352a;
}
.ai-message .message-header {
  font-size: 12px;
  color: #5b7166;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  margin-bottom: 12px;
  font-weight: 700;
}
.ai-message .message-body {
  white-space: pre-wrap;
  word-break: break-word;
  line-height: 1.75;
  color: #1f3d31;
  font-size: 14px;
}
.ai-message .message-body strong { color: #0f2f22; }
.ai-message .message-body code {
  background: #eef6f1;
  border-radius: 6px;
  padding: 2px 6px;
  color: #0f2f22;
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px;
}
.ai-message .code-banner {
  margin-top: 18px;
  padding: 12px 14px;
  border-radius: 10px;
  background: rgba(8, 116, 71, 0.08);
  border: 1px solid rgba(8, 116, 71, 0.18);
  color: #17352a;
  font-size: 13px;
  line-height: 1.6;
}
.ai-message .code-banner strong {
  color: #087447;
}
.message-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 16px;
}
.message-actions button {
  min-height: 38px;
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.04);
  color: var(--text);
  cursor: pointer;
  font-size: 12px;
  font-weight: 600;
}
.message-actions button.primary {
  background: var(--accent-gradient);
  border-color: transparent;
}

.inline-loader {
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--muted);
  font-size: 13px;
  font-weight: 600;
}
.inline-loader .mini-loader {
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: var(--accent);
  animation: miniPulse 1.2s infinite ease-in-out;
}
@keyframes miniPulse {
  0% { transform: scale(0.7); opacity: 0.4; }
  50% { transform: scale(1); opacity: 1; }
  100% { transform: scale(0.7); opacity: 0.4; }
}

@media (max-width: 760px) {
  .prompt-builder-form {
    grid-template-columns: 1fr;
  }
  .prompt-toc-header {
    align-items: flex-start;
    flex-direction: column;
  }
  .prompt-toc-switch {
    width: 100%;
  }
  .form-actions {
    width: 100%;
  }
  .form-actions button {
    flex: 1 1 100%;
  }
  .message-actions button {
    flex: 1 1 calc(50% - 8px);
  }
}

@media (max-width: 520px) {
  .prompt-builder-panel,
  .prompt-toc-panel,
  .ai-message-board {
    padding: 14px;
  }
  .prompt-toc-header h2 {
    font-size: 20px;
  }
  .ai-message .message-body {
    font-size: 13px;
  }
  .toc-input {
    letter-spacing: 0.08em;
    font-size: 13px;
  }
}


/* A4 table-of-contents typography and aligned page-number leaders */
.a4-page.toc-page .a4-content {text-align:left}
.a4-page.toc-page .toc-lines h2 {border:0!important;border-left:0!important;padding:0!important;margin:0 0 20px!important;text-align:left!important;font-weight:800!important}
.a4-page.toc-page .toc-row {display:flex;align-items:baseline;gap:12px;width:100%;margin:0 0 7px;line-height:1.55;text-align:left;break-inside:avoid;min-width:0}
.a4-page.toc-page .toc-label {flex:1 1 auto;min-width:0;text-align:left;overflow-wrap:anywhere;font-weight:500}
.a4-page.toc-page .toc-leader {display:none}
.a4-page.toc-page .toc-page {flex:0 0 42px;margin-left:auto;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap;font-weight:600;color:#334155}
.a4-page.toc-page .toc-lines h2 {margin-bottom:18px !important}

/* Saved-paper workflow controls */
.workflow-output-actions {
  display:flex; align-items:center; flex-wrap:wrap; gap:8px;
  max-width:860px; margin:14px auto 24px; padding:11px 12px;
  border:1px solid var(--border); border-radius:14px;
  background: linear-gradient(180deg, rgba(255,255,255,.04), rgba(255,255,255,.015));
  box-shadow: 0 8px 20px rgba(2,6,23,0.12);
}
.workflow-output-actions button, .workflow-merge-btn {
  min-height:36px; padding:8px 14px; border:1px solid var(--border);
  border-radius:10px; color:var(--text); background:rgba(255,255,255,.05);
  font-size:12px; font-weight:600; cursor:pointer;
  transition: transform .15s ease, background .15s ease, border-color .15s ease, box-shadow .15s ease;
}
.workflow-output-actions button:hover:not(:disabled), .workflow-merge-btn:hover:not(:disabled) {
  background: rgba(255,255,255,.08);
  transform: translateY(-1px);
}
.workflow-output-actions button.primary, .workflow-merge-btn {
  color:#fff; background:var(--accent-gradient); border-color:transparent;
  box-shadow: 0 8px 16px rgba(99,102,241,0.28), inset 0 1px 0 rgba(255,255,255,0.18);
}
.workflow-output-actions button.primary:hover:not(:disabled), .workflow-merge-btn:hover:not(:disabled) {
  box-shadow: 0 12px 22px rgba(99,102,241,0.36), inset 0 1px 0 rgba(255,255,255,0.22);
}
.workflow-output-actions button:disabled, .workflow-merge-btn:disabled {opacity:.5;cursor:wait;transform:none}
.resend-menu { position: relative; display: inline-flex; }
.resend-menu > summary {
  list-style: none; min-height: 36px; padding: 8px 14px; border: 1px solid var(--border);
  border-radius: 10px; color: var(--text); background: rgba(255,255,255,.05);
  font-size: 12px; font-weight: 600; cursor: pointer; display: inline-flex; align-items: center; gap: 6px;
}
.resend-menu > summary::-webkit-details-marker { display: none; }
.resend-menu > summary::after { content: "▾"; font-size: 10px; opacity: .8; }
.resend-menu[open] > summary { background: rgba(255,255,255,.08); }
.resend-menu .resend-panel {
  position: absolute; left: 0; bottom: calc(100% + 6px); z-index: 40;
  min-width: 220px; padding: 6px; border-radius: 12px;
  border: 1px solid var(--border); background: var(--sidebar);
  box-shadow: var(--shadow-soft);
}
.resend-menu .resend-panel button {
  display: block; width: 100%; text-align: left; min-height: 40px;
  padding: 8px 12px; border: 0; border-radius: 8px; background: transparent;
  color: var(--text); font-size: 12px; font-weight: 600; cursor: pointer;
}
.resend-menu .resend-panel button:hover { background: rgba(255,255,255,.06); }
.resend-menu .resend-panel button small {
  display: block; font-weight: 500; color: var(--muted); font-size: 11px; margin-top: 2px;
}
.inline-edit-toggle {display:inline-flex;align-items:center;gap:7px;color:var(--muted);font-size:12px;font-weight:600;padding:0 5px}
.inline-edit-toggle input {accent-color:var(--accent);width:15px;height:15px}
.workflow-editor {max-width:860px;margin:10px auto 18px;padding:12px;border:1px solid var(--border);border-radius:12px;background:var(--panel)}
.workflow-editor textarea {display:block;width:100%;min-height:220px;resize:vertical;padding:12px;border:1px solid var(--border);border-radius:9px;background:var(--bg);color:var(--text);font:13px/1.6 ui-monospace,monospace;outline:none}
.workflow-editor .editor-actions {display:flex;gap:8px;justify-content:flex-end;margin-top:10px;flex-wrap:wrap}
.workflow-status {max-width:860px;margin:8px auto;padding:10px 12px;border-radius:9px;background:rgba(99,102,241,.1);color:var(--muted);font-size:12px}
.workflow-merged-note {max-width:860px;margin:10px auto;padding:10px 12px;border:1px solid var(--border);border-radius:9px;color:var(--muted);font-size:12px}
@media(max-width:600px){
  .workflow-output-actions {margin:10px 0 18px;padding:9px;gap:7px}
  .workflow-output-actions button {flex:1 1 calc(50% - 7px);min-height:40px}
  .inline-edit-toggle {flex:1 1 100%;padding:7px 3px}
  .workflow-editor {margin:10px 0;padding:10px}
  .workflow-editor textarea {min-height:180px;font-size:12px}
}
@media print { .workflow-output-actions,.workflow-editor,.workflow-status,.workflow-merge-btn,.workflow-merged-note {display:none!important} }

/* ========== FIGURE / IMAGE SUPPORT ========== */
.tp-figure {
  position: relative;
  display: block;
  max-width: 100%;
  margin: 22px auto;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}
.tp-figure img {
  max-width: 100%;
  max-height: 420px;
  height: auto;
  width: auto;
  object-fit: contain;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  background: #f8fafc;
  display: block;
  margin: 0 auto;
  cursor: pointer;
  user-select: none;
  -webkit-user-drag: none;
}
.tp-figure.selected img {
  outline: 2px solid #4f46e5;
  outline-offset: 3px;
}
.tp-figure .fig-caption {
  display: block;
  margin-top: 8px;
  font-family: 'Inter', sans-serif;
  font-size: 13px;
  font-weight: 600;
  color: #334155;
  text-align: center;
  line-height: 1.4;
}
.tp-figure .fig-caption .fig-label {
  font-weight: 800;
  color: #0f172a;
}
.tp-figure-handles {
  display: none;
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 5;
}
.tp-figure.selected .tp-figure-handles {
  display: block;
}
.tp-handle {
  position: absolute;
  width: 14px;
  height: 14px;
  background: #4f46e5;
  border: 2px solid #fff;
  border-radius: 50%;
  pointer-events: auto;
  cursor: move;
  box-shadow: 0 2px 6px rgba(0,0,0,.25);
  z-index: 6;
}
.tp-handle.move {
  top: -7px;
  left: 50%;
  transform: translateX(-50%);
  cursor: grab;
}
.tp-handle.move:active { cursor: grabbing; }
.tp-handle.resize {
  top: 50%;
  left: -7px;
  transform: translateY(-50%);
  cursor: ew-resize;
}
.tp-handle.delete {
  top: -10px;
  right: -10px;
  width: 22px;
  height: 22px;
  background: #ef4444;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 14px;
  font-weight: 700;
  line-height: 1;
  cursor: pointer;
  border: 2px solid #fff;
}
.tp-handle.delete:hover { background: #dc2626; }

/* Image upload panel */
.tp-image-panel {
  max-width: 860px;
  margin: 12px auto 18px;
  padding: 18px;
  border: 1px solid var(--border);
  border-radius: 16px;
  background: linear-gradient(165deg, rgba(99,102,241,0.08), var(--panel) 35%);
  box-shadow: var(--shadow-card);
  display: none;
}
.tp-image-panel.show { display: block; animation: fadeIn 0.25s ease; }
.tp-image-panel h4 {
  font-size: 14px;
  font-weight: 700;
  margin-bottom: 10px;
  color: var(--text);
}
.tp-image-panel .hint {
  font-size: 12px;
  color: var(--muted);
  margin-bottom: 12px;
  line-height: 1.5;
}
.tp-image-panel .row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
  margin-bottom: 10px;
}
.tp-image-panel input[type="text"],
.tp-image-panel input[type="file"] {
  flex: 1;
  min-width: 180px;
  padding: 9px 12px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--bg);
  color: var(--text);
  font-size: 13px;
}
.tp-image-panel .preview-box {
  width: 100%;
  max-height: 220px;
  overflow: hidden;
  border: 1px dashed var(--border);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255,255,255,.03);
  margin: 8px 0 12px;
  min-height: 80px;
}
.tp-image-panel .preview-box img {
  max-width: 100%;
  max-height: 200px;
  object-fit: contain;
}
.tp-image-panel .actions {
  display: flex;
  gap: 8px;
  justify-content: flex-end;
  flex-wrap: wrap;
}
.tp-image-panel .actions button {
  min-height: 36px;
  padding: 8px 14px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  border: 1px solid var(--border);
  background: rgba(255,255,255,.04);
  color: var(--text);
}
.tp-image-panel .actions button.primary {
  background: var(--accent-gradient);
  border-color: transparent;
  color: #fff;
}
.tp-image-panel .status {
  font-size: 12px;
  color: var(--muted);
  margin-top: 8px;
  min-height: 16px;
}
.tp-image-panel .status.error { color: #fca5a5; }
.tp-image-panel .status.success { color: #a7f3d0; }

/* AI-suggested illustration slots */
.tp-image-placeholder {
  display:flex; flex-direction:column; align-items:center; justify-content:center; gap:7px;
  width:min(78%,520px); min-height:150px; margin:22px auto; padding:22px 18px;
  border:2px dashed rgba(8,116,71,.48); border-radius:12px; background:rgba(8,116,71,.045);
  color:var(--paper-text); text-align:center; cursor:pointer; break-inside:avoid;
}
.tp-image-placeholder:hover, .tp-image-placeholder:focus { outline:2px solid rgba(8,116,71,.25); background:rgba(8,116,71,.09); }
.tp-image-placeholder.dragover {
  outline: 2px solid #087447;
  background: rgba(8,116,71,.16);
  border-color: #087447;
  transform: scale(1.01);
}
.tp-placeholder-icon { width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#087447;color:#fff;font-size:24px;line-height:1; }
.tp-placeholder-action { color:#087447;font-size:11px;font-weight:800;letter-spacing:.09em; }
.tp-image-placeholder small { max-width:95%; color:#52616b; font-size:12px; line-height:1.5; }
.fig-main-label { display:block; margin:0 0 7px; font-weight:700; font-size:13px; color:var(--paper-text); }
.image-mode-field { padding:13px 14px; border:1px solid var(--border); border-radius:12px; background:rgba(8,116,71,.045); }
.academic-level-field { padding:13px 14px; border:1px solid var(--border); border-radius:12px; background:rgba(8,116,71,.035); }
.academic-level-buttons { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px; }
.academic-level-btn { min-height:40px; border:1px solid #cbd9d0; border-radius:10px; background:#f8fbf9; color:#244638; font-size:13px; font-weight:700; cursor:pointer; transition:background .15s,border-color .15s,transform .15s; }
.academic-level-btn:hover { border-color:#168653; }
.academic-level-btn.active { background:#087447; color:#fff; border-color:#087447; box-shadow:0 2px 8px rgba(8,116,71,.18); }
@media(max-width:520px) { .academic-level-buttons { grid-template-columns:repeat(2,minmax(0,1fr)); } }

.image-mode-label { font-size:13px !important; color:var(--text) !important; }
.image-mode-help { color:var(--muted); font-size:12px; line-height:1.55; }
.image-target-label { margin:0 0 8px; color:var(--text); font-size:13px; }

@media (max-width: 900px) {
  /* Keep the desktop visual language while allowing every content surface to fit the phone. */
  .chat-area { padding:14px 10px 22px; gap:14px; overflow-x:hidden; }
  .chat-msg, .pages-container, .workflow-editor, .workflow-status { width:100%; max-width:100%; min-width:0; }
  .a4-page { width:100%; max-width:100%; min-width:0; box-sizing:border-box; padding:34px 22px; font-size:14px; line-height:1.72; overflow-wrap:anywhere; word-break:normal; }
  .a4-page .a4-content, .a4-page p, .a4-page li, .a4-page h1, .a4-page h2, .a4-page h3, .a4-page h4 { max-width:100%; overflow-wrap:anywhere; }
  .prompt-toc-shell, .prompt-builder-panel, .prompt-toc-panel { width:100%; max-width:100%; min-width:0; }
  .prompt-builder-form { grid-template-columns:minmax(0,1fr); gap:13px; }
  .prompt-builder-form .form-field { min-width:0; }
  .prompt-builder-form input, .prompt-builder-form select, .prompt-builder-form textarea { min-width:0; max-width:100%; font-size:14px; }
  .workflow-output-actions { flex-wrap:wrap; }
  .workflow-output-actions button { min-width:0; }
  .tp-image-placeholder { width:94%; min-height:130px; padding:18px 12px; }
}
@media (max-width: 520px) {
  .topbar .heading { font-size:14px; }
  .welcome-placeholder { padding:22px 18px; }
  .input-hint { text-align:left; padding-right:0; }
  .chat-msg.ai-normal { padding:13px 12px; font-size:14px; }
  .a4-page { padding:28px 18px; font-size:13.5px; }
  .prompt-builder-panel { padding:12px; }
  .prompt-toc-header { align-items:flex-start; gap:10px; flex-wrap:wrap; }
  .prompt-toc-switch { max-width:100%; white-space:normal; }
  .workflow-output-actions button { flex:1 1 calc(50% - 7px); }
}

@media print {
  .tp-figure-handles, .tp-image-panel, .tp-handle, .tp-image-placeholder { display: none !important; }
  .tp-figure img { outline: none !important; max-height: none; }
}




/* Section-preserving merged document */
.merged-paper-heading{max-width:860px;margin:8px auto 14px;color:var(--text);font-weight:800}
.merged-pages{display:flex;flex-direction:column;gap:16px;max-width:860px;width:100%;margin:0 auto}
.merged-pages .a4-page{flex:0 0 auto;break-after:page;page-break-after:always}
.merged-pages .a4-page:last-child{break-after:auto;page-break-after:auto}
@media print{
  #chatArea>.chat-msg:not(#mergedPaperOutput){display:none!important}
  #mergedPaperOutput{display:block!important;max-width:none!important;width:100%!important;margin:0!important}
  #mergedPaperOutput .merged-paper-heading{display:none!important}
  #mergedPaperOutput .merged-pages{display:block!important;width:100%!important;max-width:none!important}
  #mergedPaperOutput .a4-page{width:210mm!important;height:297mm!important;min-height:297mm!important;max-height:297mm!important;box-sizing:border-box!important;margin:0!important;padding:25.4mm!important;border:0!important;border-radius:0!important;box-shadow:none!important;overflow:hidden!important}
  #mergedPaperOutput .a4-page .a4-content{overflow-wrap:anywhere}
  #mergedPaperOutput .a4-page .page-number{position:absolute!important;bottom:12mm!important;right:18mm!important}
  #mergedPaperOutput .a4-footer{display:none!important}
}


/* =========================================================
   MONKEY SCOUT CORPORATE EMERALD THEME
   Visual-only layer: preserves the existing workflow markup.
   ========================================================= */
:root {
  --bg: #f4f8f5;
  --bg-glow: radial-gradient(1000px 520px at 0% 0%, rgba(9, 105, 66, .09), transparent 54%),
             radial-gradient(900px 460px at 100% 0%, rgba(21, 128, 82, .06), transparent 52%);
  --sidebar: #073f2d;
  --panel: #ffffff;
  --card: #ffffff;
  --card-hover: #f0f7f2;
  --accent: #087447;
  --accent-hover: #065f3a;
  --accent-soft: rgba(8, 116, 71, .11);
  --accent-gradient: linear-gradient(135deg, #15945d 0%, #087447 58%, #075c3b 100%);
  --text: #17352a;
  --muted: #64796e;
  --border: rgba(7, 63, 45, .13);
  --soft-border: rgba(7, 63, 45, .07);
  --danger: #dc5757;
  --success: #138653;
  --paper-bg: #ffffff;
  --paper-text: #1e293b;
  --shadow-soft: 0 20px 48px rgba(7, 63, 45, .12);
  --shadow-card: 0 8px 24px rgba(7, 63, 45, .07);
}
[data-theme="light"], [data-theme="dark"] {
  --bg: #f4f8f5;
  --bg-glow: radial-gradient(1000px 520px at 0% 0%, rgba(9, 105, 66, .09), transparent 54%),
             radial-gradient(900px 460px at 100% 0%, rgba(21, 128, 82, .06), transparent 52%);
  --sidebar: #073f2d;
  --panel: #ffffff;
  --card: #ffffff;
  --card-hover: #f0f7f2;
  --accent: #087447;
  --accent-hover: #065f3a;
  --accent-soft: rgba(8, 116, 71, .11);
  --text: #17352a;
  --muted: #64796e;
  --border: rgba(7, 63, 45, .13);
  --soft-border: rgba(7, 63, 45, .07);
  --paper-bg: #ffffff;
  --paper-text: #1e293b;
  --shadow-soft: 0 20px 48px rgba(7, 63, 45, .12);
  --shadow-card: 0 8px 24px rgba(7, 63, 45, .07);
}
body { background-color: var(--bg); color: var(--text); }
.sidebar { background: linear-gradient(180deg, #06432f 0%, #063724 100%); color: #f5fff8; border-right: 1px solid rgba(255,255,255,.10); }
.sidebar .logo, .sidebar .menu-left, .sidebar .profile-info .name { color: #f5fff8; }
.sidebar .menu-section-title, .sidebar .profile-info .email { color: rgba(235,255,242,.66); }
.sidebar .menu-item { color: rgba(235,255,242,.78); }
.sidebar .menu-item:hover { color: #fff; background: rgba(255,255,255,.09); border-color: rgba(255,255,255,.10); }
.sidebar .menu-item.active { color: #fff; background: rgba(255,255,255,.14); border-color: rgba(190,255,215,.22); box-shadow: inset 3px 0 #9be0b6; }
.sidebar .submenu-item { color: rgba(235,255,242,.72); }
.sidebar .submenu-item:hover { color: #fff; background: rgba(255,255,255,.09); }
.sidebar .profile-box:hover { background: rgba(255,255,255,.08); }
.logo-dot, .profile-avatar { background: linear-gradient(135deg,#a8e7bd,#15945d 55%,#075c3b); box-shadow: 0 8px 20px rgba(0,0,0,.18); }
.topbar { background: rgba(255,255,255,.92); border-bottom: 1px solid var(--border); box-shadow: 0 3px 16px rgba(7,63,45,.035); }
.topbar .heading { background: none; color: #124b35; -webkit-text-fill-color: currentColor; }
.chat-area { background: transparent; }
.welcome-placeholder { background: linear-gradient(155deg,#ffffff 0%,#f0f8f2 100%); border-color: rgba(8,116,71,.15); color: #64796e; }
.welcome-placeholder::before { background: radial-gradient(circle,rgba(21,148,93,.13),transparent 70%); }
.welcome-placeholder h2 { color: #104b34; }
.chat-msg.user { background: linear-gradient(135deg,#128653,#075c3b); box-shadow: 0 8px 18px rgba(8,116,71,.15); }
.chat-msg.ai-normal, .prompt-builder-panel, .prompt-toc-panel, .ai-message-board,
.prompt-toc-header, .document-stats, .tp-image-panel { background: #fff; border-color: var(--border); box-shadow: var(--shadow-card); }
.ai-message { background: #fff; border-color: var(--border); color: #17352a; }
.ai-message .message-body { color: #1f3d31; }
.ai-message .message-header { color: #5b7166; }
.form-field input, .form-field select, .form-field textarea, .toc-input { background: #f8fbf9; color: #17352a; border-color: #d7e5dc; }
.form-field input:focus, .form-field select:focus, .form-field textarea:focus, .toc-input:focus { border-color: #168653; box-shadow: 0 0 0 3px rgba(8,116,71,.12); }
.primary-btn, .prompt-toc-switch.primary, .btn-icon { background: var(--accent-gradient); box-shadow: 0 8px 18px rgba(8,116,71,.18); }
.secondary-btn, .subtle-btn, .code-btn, .prompt-toc-switch, .copy-latest-btn { background: #f7fbf8; color: #15543a; border-color: #d8e7dd; }
.ai-fab { background: linear-gradient(145deg,#15945d,#075c3b); box-shadow: 0 12px 28px rgba(7,92,59,.34),0 0 0 4px rgba(21,148,93,.12),inset 0 1px 0 rgba(255,255,255,.25); touch-action: none; user-select: none; -webkit-user-select: none; }
.ai-chat-window { background: #fff; border-color: #d8e7dd; box-shadow: 0 22px 60px rgba(7,63,45,.20); color: #17352a; }
.ai-chat-header { background: #073f2d; color: #fff; border-bottom-color: rgba(255,255,255,.12); touch-action: none; }
.ai-chat-header .title { color: #fff; }
.ai-chat-header .title .dot { background: linear-gradient(135deg,#a8e7bd,#15945d); }
.ai-chat-header .controls button { background: rgba(255,255,255,.12); color: #fff; }
.ai-chat-body { background: #f5f9f6; }
.ai-chat-msg.ai { background: #fff; color: #17352a; border-color: #dce9e0; }
.ai-chat-msg.user { background: linear-gradient(135deg,#128653,#075c3b); }
.ai-chat-input { background: #fff; border-top-color: #e0ebe4; }
.ai-chat-input input { background: #f7fbf8; color: #17352a; border-color: #d8e7dd; }
.ai-chat-input input:focus { border-color: #168653; box-shadow: 0 0 0 3px rgba(8,116,71,.12); }
.menu-item.active { border-color: rgba(8,116,71,.2); }
.status-box.success { color: #087447; }
.tp-figure.selected img { outline-color: #087447; }
.tp-handle { background: #087447; }

@media (max-width: 900px) {
  .ai-chat-window { width: min(420px, calc(100vw - 24px)); max-width: calc(100vw - 24px); height: min(620px, calc(100dvh - 110px)); max-height: calc(100dvh - 110px); right: 12px; bottom: 88px; }
  .ai-fab { width: 56px; height: 56px; right: 16px; bottom: 16px; }
}
@media (max-width: 600px) {
  body { overflow: hidden; }
  .topbar { min-height: 58px; height: 58px; padding: 0 12px; }
  .chat-area { padding: 12px 10px 18px; gap: 14px; }
  .input-container { padding: 10px 10px calc(12px + env(safe-area-inset-bottom)); }
  .input-bar { gap: 8px; padding: 8px 9px 8px 12px; border-radius: 14px; }
  .btn-icon { width: 40px; height: 40px; min-width: 40px; }
  .a4-page { padding: 28px 18px; }
  .ai-chat-window { left: 12px !important; right: 12px !important; width: auto; bottom: calc(82px + env(safe-area-inset-bottom)); height: min(68dvh, 560px); max-height: calc(100dvh - 110px); border-radius: 16px; }
  .ai-chat-header { padding: 13px 14px; }
  .ai-chat-body { padding: 12px; }
  .ai-chat-input { padding: 10px; padding-bottom: calc(10px + env(safe-area-inset-bottom)); }
  .ai-fab { right: 16px; bottom: calc(16px + env(safe-area-inset-bottom)); width: 54px; height: 54px; }
  .ai-fab svg { width: 22px; height: 22px; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior: auto !important; animation-duration: .01ms !important; transition-duration: .01ms !important; }
}

/* Merged paper download bar */
.merged-download-bar {
  max-width: 860px;
  margin: 18px auto 28px;
  padding: 14px 16px;
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  justify-content: flex-end;
  align-items: center;
  border: 1px solid var(--border);
  border-radius: 14px;
  background: linear-gradient(180deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02));
  box-shadow: 0 8px 20px rgba(2, 6, 23, 0.12);
}
.merged-download-bar .download-label {
  margin-right: auto;
  font-size: 12.5px;
  font-weight: 600;
  color: var(--muted);
}
.merged-download-btn {
  min-height: 40px;
  padding: 9px 16px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: rgba(255,255,255,0.05);
  color: var(--text);
  font-size: 13px;
  font-weight: 650;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: transform 0.15s ease, background 0.15s ease, box-shadow 0.15s ease;
}
.merged-download-btn:hover:not(:disabled) {
  background: rgba(255,255,255,0.09);
  transform: translateY(-1px);
}
.merged-download-btn.primary {
  color: #fff;
  background: var(--accent-gradient);
  border-color: transparent;
  box-shadow: 0 10px 20px rgba(99,102,241,0.28), inset 0 1px 0 rgba(255,255,255,0.18);
}
.merged-download-btn.primary:hover:not(:disabled) {
  box-shadow: 0 14px 26px rgba(99,102,241,0.36), inset 0 1px 0 rgba(255,255,255,0.22);
}
.merged-download-btn:disabled {
  opacity: 0.55;
  cursor: wait;
  transform: none;
}
.merged-download-btn svg {
  width: 16px;
  height: 16px;
  stroke: currentColor;
  fill: none;
  stroke-width: 2;
}
@media (max-width: 600px) {
  .merged-download-bar {
    margin: 14px 0 22px;
    justify-content: stretch;
  }
  .merged-download-bar .download-label {
    width: 100%;
    margin: 0 0 4px;
  }
  .merged-download-btn {
    flex: 1 1 calc(50% - 10px);
    justify-content: center;
  }
}
@media print {
  .merged-download-bar { display: none !important; }
}

 .recent-delete-dots{padding:2px 7px;color:inherit;cursor:pointer;font-size:18px;border-radius:6px}.recent-delete-dots:hover{background:rgba(255,255,255,.1)}.recent-delete-menu button{background:var(--card);color:var(--danger);padding:9px 12px;border-radius:8px;cursor:pointer;border:1px solid var(--border)}

/* First-visit Monkey Scout walkthrough */
.ms-tour-backdrop{position:fixed;inset:0;background:rgba(3,18,12,.62);backdrop-filter:blur(3px);z-index:5000;display:none;align-items:center;justify-content:center;padding:18px}
.ms-tour-backdrop.show{display:flex}
.ms-tour-card{width:min(480px,100%);background:#fff;color:#17352a;border:1px solid #dce9e1;border-radius:18px;padding:22px;box-shadow:0 24px 80px rgba(0,0,0,.35);font-family:Inter, sans-serif}
.ms-tour-top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}
.ms-tour-step{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#087447}
.ms-tour-close{border:0;background:#eef5f0;color:#315b47;border-radius:8px;padding:7px 10px;cursor:pointer}
.ms-tour-card h3{font-size:21px;line-height:1.25;margin:0 0 9px;color:#123b29}
.ms-tour-card p{font-size:14px;line-height:1.65;color:#496455;margin:0 0 18px}
.ms-tour-progress{height:5px;background:#e8f0eb;border-radius:99px;overflow:hidden;margin:0 0 18px}
.ms-tour-progress span{display:block;height:100%;background:#0b8b5a;border-radius:99px;transition:width .2s ease}
.ms-tour-actions{display:flex;align-items:center;justify-content:space-between;gap:10px}
.ms-tour-actions button{border-radius:9px;padding:10px 15px;font-size:13px;font-weight:700;cursor:pointer}
.ms-tour-skip{background:transparent;color:#64786c;border:1px solid #dce8e0}
.ms-tour-next{background:#087447;color:#fff;border:1px solid #087447;min-width:104px}
.ms-tour-highlight{position:relative!important;z-index:5001!important;outline:3px solid #16a36a!important;outline-offset:4px!important;border-radius:8px!important}
.workflow-editor .rich-editor-toolbar{display:flex;align-items:center;flex-wrap:wrap;gap:6px;padding:8px;margin-bottom:9px;border:1px solid var(--border);border-radius:9px;background:var(--card)}
.workflow-editor .rich-editor-toolbar button,.workflow-editor .rich-editor-toolbar select{min-height:34px;padding:6px 9px;border:1px solid var(--border);border-radius:7px;background:var(--panel);color:var(--text);font-size:12px;cursor:pointer}
.workflow-editor .rich-editor-toolbar button{font-weight:700;min-width:34px}
.workflow-editor .rich-editor-toolbar button:hover{background:var(--accent-soft)}
.workflow-editor .rich-edit-area{min-height:320px;max-height:70vh;overflow:auto;padding:24px 28px;background:#fff;color:#1e293b;border:1px solid #d7e0dc;border-radius:9px;outline:none;font-family:Merriweather,Georgia,serif;font-size:15px;line-height:1.82;text-align:justify}
.workflow-editor .rich-edit-area h1,.workflow-editor .rich-edit-area h2,.workflow-editor .rich-edit-area h3{font-family:Inter,sans-serif;color:#0f172a;margin:20px 0 10px}
.workflow-editor .rich-edit-area p{margin:0 0 14px;text-align:justify}
.workflow-editor .rich-edit-area ol,.workflow-editor .rich-edit-area ul{padding-left:28px;margin:12px 0}
.workflow-editor .rich-edit-area li{margin-bottom:7px}
@media(max-width:600px){.ms-tour-card{padding:18px}.workflow-editor .rich-edit-area{padding:18px 14px;min-height:260px;font-size:14px}.workflow-editor .rich-editor-toolbar{gap:5px}}

</style>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
<script defer src="https://unpkg.com/docx@9/dist/index.iife.js"></script>
<script defer src="https://unpkg.com/docx@9/dist/math.umd.cjs"></script>
<script defer src="https://unpkg.com/docx@9/dist/html.umd.cjs"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/FileSaver.js/2.0.5/FileSaver.min.js"></script>
</head>
<body>

<div class="overlay" id="overlay"></div>

<div class="ms-tour-backdrop" id="msTourBackdrop" role="dialog" aria-modal="true" aria-labelledby="msTourTitle">
  <div class="ms-tour-card">
    <div class="ms-tour-top"><span class="ms-tour-step" id="msTourStep">STEP 1 OF 7</span><button class="ms-tour-close" type="button" id="msTourClose" aria-label="Close guide">✕</button></div>
    <div class="ms-tour-progress"><span id="msTourProgress" style="width:14.28%"></span></div>
    <h3 id="msTourTitle">Welcome to Monkey Scout</h3>
    <p id="msTourText">This short guide will show you around your workspace.</p>
    <div class="ms-tour-actions"><button class="ms-tour-skip" type="button" id="msTourSkip">Skip guide</button><button class="ms-tour-next" type="button" id="msTourNext">Next</button></div>
  </div>
</div>


<div class="sidebar" id="sidebar">
  <div class="logo">
    <div class="logo-dot"></div>
    Monkey Scout
  </div>

  <div class="menu-section-title">Workspace</div>

  <div class="menu-item" id="newChatBtn">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>
      New Project
    </div>
  </div>

  <div class="menu-item active" id="dashboardBtn">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>
      Dashboard
    </div>
  </div>

  <div class="menu-item" id="promptTocBtn">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M4 5h16M4 10h16M4 15h10M4 20h7"/><path d="M18 15v6m-3-3h6"/></svg>
      Prompt / TOC
    </div>
  </div>

  <div class="menu-item" id="historyToggle">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
      Recent Papers
    </div>
    <span id="historyArrow" style="font-size:10px; transition: transform 0.2s ease;">❯</span>
  </div>
  <div class="submenu" id="historySubmenu"></div>

  <div class="menu-item" id="restartMsTourBtn" role="button" tabindex="0"><div class="menu-left">Start Quick Tour</div></div>

  <a class="menu-item" href="guide.html" style="display:flex;align-items:center;text-decoration:none;">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 5.5v16M8 7h8M8 11h8"/></svg>
      Student Guide
    </div>
  </a>

  <a class="menu-item" href="https://wa.me/2349136573852?text=Good%20day%2C%20Monkey%20Scout%20team!%20I%20really%20need%20your%20help.%20Please%20assist%20me%20with%20my%20question.%20Thank%20you." target="_blank" rel="noopener noreferrer" style="display:flex;align-items:center;text-decoration:none;">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 20l1.2-5.3A8.4 8.4 0 1 1 21 11.5Z"/><path d="M8.8 8.5c.2-.5.5-.5.8-.5h.5c.2 0 .4.1.5.4l.7 1.6c.1.2.1.4-.1.6l-.5.6c-.2.2-.2.4 0 .6.5.8 1.2 1.5 2 2 .2.1.4.1.6-.1l.7-.8c.2-.2.4-.2.6-.1l1.5.7c.3.1.4.3.4.5 0 .4-.2 1-.6 1.3-.4.4-1 .6-1.6.5-1-.1-2.3-.7-3.7-2-1.4-1.2-2.2-2.6-2.5-3.6-.2-.7 0-1.3.2-1.7Z"/></svg>
      Contact Support
    </div>
  </a>

  <div class="menu-item" id="settingsNavBtn" onclick="window.location='settings.html'">
    <div class="menu-left">
      <svg viewBox="0 0 24 24"><path d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/><circle cx="12" cy="12" r="3"/></svg>
      Settings
    </div>
  </div>

  <div class="sidebar-bottom">
    <div class="profile-box" onclick="window.location='settings.html'">
      <div class="profile-avatar" id="profileAvatar">G</div>
      <div class="profile-info">
        <div class="name" id="profileName">Guest User</div>
        <div class="email" id="profileEmail">guest@monkeyscout.com</div>
      </div>
    </div>
  </div>
</div>

<div class="main">
  <div class="topbar">
    <button class="dots-btn nav-toggle" id="navToggle" aria-label="Toggle Navigation">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>

    <div class="heading">Academic Editor</div>

    <div class="top-actions">
      <button class="dots-btn" id="dotsBtn" aria-label="More options">
        <svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>
      </button>
      <div class="dropdown-menu" id="dotsMenu">
        <div style="color: white;" id="menuNewChat">New Workspace</div>
        <div style="color: white;" onclick="window.location='settings.html'">Account Settings</div>
        <div class="danger" onclick="window.location='https://monkeyscout.cv/#sign-in'">Sign Out</div>
      </div>
    </div>
  </div>

  <!-- Dashboard — separate full-page view (not shared with New Project / Prompt-TOC) -->
  <div id="dashboardHome" style="display:none;flex:1;overflow-y:auto;padding:0;background:transparent;">
    <div style="max-width:1080px;margin:0 auto;padding:26px 26px 48px;">
      <!-- Account + greeting card -->
      <div style="display:grid;grid-template-columns:1.4fr 0.9fr;gap:14px;margin-bottom:18px;">
        <div style="background:var(--card);border:1px solid var(--border);border-radius:18px;padding:22px 24px;box-shadow:var(--shadow-card);display:flex;gap:16px;align-items:center;">
          <div id="dashAvatar" style="width:56px;height:56px;border-radius:16px;background:linear-gradient(135deg,#0c8b5a,#075b3d);color:#fff;display:grid;place-items:center;font-weight:800;font-size:22px;flex-shrink:0;box-shadow:0 10px 22px rgba(7,91,61,.28);">U</div>
          <div style="min-width:0;flex:1;">
            <div style="font-size:12px;font-weight:700;color:var(--muted);letter-spacing:.04em;" id="dashGreetingLine">Good day</div>
            <div style="font-size:22px;font-weight:800;letter-spacing:-0.03em;color:var(--text);margin:4px 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;" id="dashUsername">User</div>
            <div style="font-size:13px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;" id="dashUserEmail">—</div>
          </div>
        </div>
        <div style="background:linear-gradient(145deg,#0c8b5a 0%,#075b3d 55%,#053d28 100%);color:#fff;border-radius:18px;padding:22px 24px;box-shadow:0 16px 36px rgba(7,91,61,.32);display:flex;flex-direction:column;justify-content:center;">
          <div style="font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;opacity:.88;margin-bottom:6px;">Total credits</div>
          <div style="font-size:40px;font-weight:800;letter-spacing:-0.04em;line-height:1;" id="dashCreditBalance">∞</div>
          <div style="font-size:13px;opacity:.92;margin-top:8px;">Unlimited Credit</div>
        </div>
      </div>

      <!-- Stats -->
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:18px;">
        <div style="background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px 18px;box-shadow:var(--shadow-card);">
          <div style="font-size:11px;color:var(--muted);font-weight:700;text-transform:uppercase;letter-spacing:.07em;">Papers generated</div>
          <div style="font-size:26px;font-weight:800;margin-top:8px;color:var(--text);" id="dashStatProjects">0</div>
        </div>
        <div style="background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px 18px;box-shadow:var(--shadow-card);">
          <div style="font-size:11px;color:var(--muted);font-weight:700;text-transform:uppercase;letter-spacing:.07em;">Documents ready</div>
          <div style="font-size:26px;font-weight:800;margin-top:8px;color:var(--text);" id="dashStatDocs">0</div>
        </div>
        <div style="background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px 18px;box-shadow:var(--shadow-card);">
          <div style="font-size:11px;color:var(--muted);font-weight:700;text-transform:uppercase;letter-spacing:.07em;">Images saved</div>
          <div style="font-size:26px;font-weight:800;margin-top:8px;color:var(--text);" id="dashStatImages">0</div>
        </div>
      </div>

      <!-- Quick actions -->
      <div style="margin-bottom:18px;">
        <div style="font-size:13px;font-weight:700;margin-bottom:10px;color:var(--text);">Quick actions</div>
        <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;">
          <button type="button" id="dashNewProject" style="text-align:left;border:1px solid var(--border);border-radius:14px;padding:14px;background:var(--card);color:var(--text);cursor:pointer;box-shadow:var(--shadow-card);">
            <div style="font-weight:700;font-size:13px;margin-bottom:3px;">+ New Project</div>
            <div style="font-size:11.5px;color:var(--muted);">Open the editor</div>
          </button>
          <button type="button" id="dashPromptToc" style="text-align:left;border:1px solid var(--border);border-radius:14px;padding:14px;background:var(--card);color:var(--text);cursor:pointer;box-shadow:var(--shadow-card);">
            <div style="font-weight:700;font-size:13px;margin-bottom:3px;">Prompt / TOC</div>
            <div style="font-size:11.5px;color:var(--muted);">Structure a paper</div>
          </button>
          <button type="button" id="dashRecent" style="text-align:left;border:1px solid var(--border);border-radius:14px;padding:14px;background:var(--card);color:var(--text);cursor:pointer;box-shadow:var(--shadow-card);">
            <div style="font-weight:700;font-size:13px;margin-bottom:3px;">Recent Papers</div>
            <div style="font-size:11.5px;color:var(--muted);">Continue a project</div>
          </button>
          <button type="button" onclick="window.location='settings.html'" style="text-align:left;border:1px solid var(--border);border-radius:14px;padding:14px;background:var(--card);color:var(--text);cursor:pointer;box-shadow:var(--shadow-card);">
            <div style="font-weight:700;font-size:13px;margin-bottom:3px;">Settings</div>
            <div style="font-size:11.5px;color:var(--muted);">Account preferences</div>
          </button>
        </div>
      </div>

      <!-- Documents + Images -->
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:14px;">
        <div style="background:var(--card);border:1px solid var(--border);border-radius:16px;padding:18px;box-shadow:var(--shadow-card);min-height:220px;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <div style="font-size:14px;font-weight:700;">Word &amp; PDF documents</div>
            <span style="font-size:11px;color:var(--muted);font-weight:600;">RE-DOWNLOAD</span>
          </div>
          <div id="dashDocumentsList" style="font-size:13px;color:var(--muted);line-height:1.55;">Loading documents…</div>
        </div>
        <div style="background:var(--card);border:1px solid var(--border);border-radius:16px;padding:18px;box-shadow:var(--shadow-card);min-height:220px;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <div style="font-size:14px;font-weight:700;">Images library</div>
            <span style="font-size:11px;color:var(--muted);font-weight:600;">REUSE IN PAPERS</span>
          </div>
          <div id="dashImagesList" style="font-size:13px;color:var(--muted);line-height:1.55;">Loading images…</div>
        </div>
      </div>

      <!-- Recent activity -->
      <div style="background:var(--card);border:1px solid var(--border);border-radius:16px;padding:18px;box-shadow:var(--shadow-card);">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <div style="font-size:14px;font-weight:700;">Recent activity</div>
          <span style="font-size:11px;color:var(--muted);font-weight:600;">LATEST</span>
        </div>
        <div id="dashRecentActivity" style="font-size:13px;color:var(--muted);line-height:1.6;">No recent activity yet.</div>
      </div>
    </div>
  </div>

  <div class="chat-area" id="chatArea" style="display:none;">
    <div class="welcome-placeholder" id="welcomeMsg">
      <h2>Monkey Scout Paper Generator</h2>
      Enter your topic or prompt below to research, structure, and generate a fully-formatted paper.
    </div>
  </div>

  <div class="chat-actions" id="chatActions">
    <button class="copy-latest-btn" id="copyLatestBtn">Copy</button>
  </div>

  <div class="input-container">
    <div class="input-bar">
      <textarea class="input" id="promptInput" rows="1" placeholder="Write a research paper outline on..."></textarea>
      <div class="action-buttons">
        <button class="btn-icon" id="micBtn" aria-label="Voice Input">
          <svg viewBox="0 0 24 24"><path d="M12 1a3 3 0 00-3 3v8a3 3 0 006 0V4a3 3 0 00-3-3z"/><path d="M19 10v2a7 7 0 01-14 0v-2M12 19v4M8 23h8"/></svg>
        </button>
        <button class="btn-icon" id="sendBtn" aria-label="Generate">
          <svg viewBox="0 0 24 24"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z"/></svg>
        </button>
      </div>
    </div>
    <div class="input-hint">Press <b>Shift + Enter</b> for a new line. Click Send to submit.</div>
  </div>
</div>

<div class="ai-fab" id="aiFab" title="AI Assistant">
  <svg viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10c1.19 0 2.34-.21 3.41-.59l4.17 1.38-1.38-4.17A9.957 9.957 0 0022 12c0-5.52-4.48-10-10-10zm-1 13H9v-2h2v2zm4 0h-2v-2h2v2zm2-4H7V9h10v2z"/></svg>
</div>

<div class="ai-chat-window" id="aiChatWindow">
  <div class="ai-chat-header" id="aiChatHeader">
    <div class="title">
      <div class="dot"></div>
      Monkey Scout Copilot
    </div>
    <div class="controls">
      <button id="aiMinimizeBtn" aria-label="Minimize">−</button>
      <button id="aiCloseBtn" aria-label="Close">×</button>
    </div>
  </div>

  <div class="ai-chat-body" id="aiChatBody">
    <div class="ai-chat-msg ai">Hello! What do we have today. Need some asscistance with your termpaper? I could be of help.</div>
  </div>

  <div class="ai-chat-input">
    <input type="text" id="aiChatInput" placeholder="Ask assistant...">
    <button id="aiChatSendBtn" aria-label="Send">
      <svg viewBox="0 0 24 24"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z"/></svg>
    </button>
  </div>
</div>

<script>
const API_URL = "https://term-paper-n4kl.onrender.com";
let currentUser = null;
let appSettings = {theme: 'system', fontSize: 16, notifications: true};
let isGenerating = false;
let recognition = null;
let isRecording = false;
let activeChatHistory = [];
let latestResultText = "";
let activePaperProjectId = null;
let activeTocCode = null;
let activePromptCode = null;
let activePaperTitle = "";
let tocGenerated = false;
let activeSectionOrder = 0;
let workflowArabicPage = 1;
let workflowBusy = false;
let activePaperMerged = false;
let workflowLastPage = 1;

const APP_VIEWS = {
  DASHBOARD: "dashboard",
  CHAT: "chat",
  PROMPT: "prompt",
  TOC: "toc"
};

const appState = {
  view: APP_VIEWS.DASHBOARD,
  promptBuilderDraft: null,
  promptBuilderResult: null,
  tocResult: null,
  tocLoading: false,
  tocDraft: ""
};

function firstAvailable(...values) {
  for (const value of values) {
    if (value !== undefined && value !== null) {
      const text = String(value).trim();
      if (text !== "") return text;
    }
  }
  return "";
}

function escapeHTML(value) {
  return String(value ?? "").replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function formatTextBlock(text) {
  if (!text) return "";
  return escapeHTML(String(text)).replace(/\\n/g, "<br>");
}

function cleanPaperText(text){
  if(!text) return "";
  let t = String(text)
    .replace(/\u200b/g,'')
    .replace(/\ufeff/g,'')
    .replace(/^\s*\.{2,}\s*$/gm,'')
    .replace(/^\s*\-{3,}\s*$/gm,'')
    .replace(/^\s*\*{3,}\s*$/gm,'')
    .replace(/^\s*End of (?:Appendices|Preliminary(?: Pages)?)\.?\s*$/gim,'')
    .replace(/(\w+)-\s*\n\s*(\w+)/g,'$1$2')
    .replace(/\\\[|\\\]|\\\(|\\\)/g, '')
    .replace(/\\(?:frac|tfrac|dfrac)\{([^}]*)\}\{([^}]*)\}/g, '($1)/($2)')
    .replace(/\\(?:text|mathrm|mathbf|textit|textbf)\{([^}]*)\}/g, '$1')
    .replace(/\\omega/g,'ω').replace(/\\alpha/g,'α').replace(/\\beta/g,'β')
    .replace(/\\gamma/g,'γ').replace(/\\theta/g,'θ').replace(/\\phi/g,'φ')
    .replace(/\\pi/g,'π').replace(/\\mu/g,'μ').replace(/\\sigma/g,'σ')
    .replace(/\\Delta/g,'Δ').replace(/\\delta/g,'δ')
    .replace(/\\cdot/g,'·').replace(/\\times/g,'×').replace(/\\pm/g,'±')
    .replace(/\^{([^{}]+)}/g,'^$1')
    .replace(/_{([^{}]+)}/g,'_$1')
    .replace(/\\[a-zA-Z]+/g, '')
    // Promote bold-only heading lines to markdown headings (text only; hashes are consumed by markdownToHTML)
    .replace(/^\s*\*\*\s*(\d+\.\d+(?:\.\d+)?\s+.+?)\s*\*\*\s*$/gm, '### $1')
    .replace(/^\s*\*\*\s*([A-Z][0-9A-Za-z\.\-\,\s\(\)\"\'\’\“]{2,120}?)\s*\*\*\s*$/gm, '### $1')
    // Normalize ALL markdown heading markers (####, #####, etc.) so none ever show raw
    .replace(/^\s*#{1,6}\s+/gm, '### ')
    .replace(/\b((?:Fig\.?|Figure)\s*\d+(?:\.\d+)*)\s+\1\b/gi, '$1')
    .replace(/\n{3,}/g,'\n\n')
    .trim();

  // Collapse progressive/streamed lines (e.g. "Amir," / "Amir, P." / "Amir, P., and …")
  {
    const rawLines = t.split(/\n/);
    const collapsed = [];
    for (const line of rawLines) {
      const cur = line.trim();
      if (!cur) { collapsed.push(line); continue; }
      if (collapsed.length) {
        const prev = collapsed[collapsed.length - 1].trim();
        if (prev && cur.startsWith(prev) && cur.length > prev.length && cur.length - prev.length < 80) {
          collapsed[collapsed.length - 1] = line;
          continue;
        }
        if (prev && prev.startsWith(cur) && prev.length > cur.length && prev.length - cur.length < 80) {
          continue;
        }
      }
      collapsed.push(line);
    }
    t = collapsed.join("\n");
  }

  const lines = t.split(/\n/);
  const fixed = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    const m1 = line.match(/^(\s*)1[.)]\s+(.+)$/);
    // Renumber runs of "1." items even when blank lines sit between them
    if (m1) {
      const indent = m1[1];
      const block = [m1[2]];
      let j = i + 1;
      while (j < lines.length) {
        const blank = !lines[j].trim();
        if (blank) { j++; continue; }
        const m2 = lines[j].match(/^(\s*)1[.)]\s+(.+)$/);
        if (m2 && m2[1] === indent) { block.push(m2[2]); j++; continue; }
        // Also accept already-numbered consecutive items that should stay sequential
        const mN = lines[j].match(new RegExp("^" + indent.replace(/[.*+?^${}()|[\\]\\]/g, "\\$&") + "(\\d+)[.)]\\s+(.+)$"));
        if (mN && Number(mN[1]) === block.length + 1) { block.push(mN[2]); j++; continue; }
        break;
      }
      if (block.length >= 2) {
        block.forEach((body, n) => fixed.push(`${indent}${n + 1}. ${body}`));
        i = j;
        continue;
      }
    }
    fixed.push(line);
    i++;
  }
  return fixed.join("\n").replace(/\n{3,}/g, "\n\n").trim();
}

// Improved markdown -> HTML

/** Renumber repeated "1." items inside Recommendations (and similar) sections in rendered HTML. */
function renumberRecommendationLists(root) {
  if (!root) return;
  const headings = root.querySelectorAll("h1, h2, h3, .a4-content h2, .a4-content h3");
  headings.forEach(h => {
    const text = (h.textContent || "").trim().toLowerCase();
    if (!/recommendation|recommendations/.test(text)) return;
    let counter = 0;
    let el = h.nextElementSibling;
    while (el && !/^H[1-3]$/.test(el.tagName || "")) {
      if (el.tagName === "OL" || el.tagName === "UL") {
        el.querySelectorAll(":scope > li").forEach(li => {
          const t = (li.textContent || "").trim();
          if (/^1[.)]\s/.test(t) || counter > 0) {
            counter++;
            // Replace leading 1. with the correct number if present
            const first = li.childNodes[0];
            if (first && first.nodeType === 3 && /^1[.)]\s/.test(first.textContent)) {
              first.textContent = first.textContent.replace(/^1[.)]\s/, counter + ". ");
            }
          }
        });
      } else if (el.tagName === "P" || el.tagName === "DIV") {
        const t = (el.textContent || "").trim();
        if (/^1[.)]\s/.test(t)) {
          counter++;
          el.innerHTML = el.innerHTML.replace(/^1[.)]\s/, counter + ". ");
        }
      }
      el = el.nextElementSibling;
    }
  });
}

function markdownToHTML(markdown) {
  if (!markdown) return "";
  const lines = String(markdown).replace(/\r/g, "").split("\n");
  const out = [];
  let paragraph = [], listItems = [], listType = null;
  let tableRows = [];
  const esc = value => String(value).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  const inline = value => esc(value)
    .replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>")
    .replace(/(?<!\*)\*([^*]+)\*(?!\*)/g,"<em>$1</em>")
    .replace(/`(.+?)`/g,"<code>$1</code>");
  const flushParagraph = () => {
    if (paragraph.length) { out.push(`<p>${inline(paragraph.join(" ").trim())}</p>`); paragraph=[]; }
  };
  const flushList = () => {
    if (listItems.length) {
      out.push(`<${listType || "ul"}>${listItems.map(item=>`<li>${inline(item)}</li>`).join("")}</${listType || "ul"}>`);
      listItems=[]; listType=null;
    }
  };
  const isSeparatorRow = (cells) => cells.length > 0 && cells.every(c => /^:?-{2,}:?$/.test(String(c).trim()) || c === "");
  const splitTableCells = (line) => {
    let s = String(line || "").trim();
    if (s.startsWith("|")) s = s.slice(1);
    if (s.endsWith("|")) s = s.slice(0, -1);
    return s.split("|").map(c => c.trim());
  };
  const expandJammedTableLine = (line) => {
    const t = String(line || "").trim();
    // Split on markdown separator rows first (keeps the separator as its own row)
    const sepRe = /(\|\s*:?-{2,}:?(?:\s*\|\s*:?-{2,}:?)+\s*\|)/g;
    let parts;
    if (sepRe.test(t) || /\|\s*-{2,}\s*\|/.test(t)) {
      parts = t.split(/(\|\s*:?-{2,}:?(?:\s*\|\s*:?-{2,}:?)+\s*\|)/);
    } else {
      parts = [t];
    }
    const rows = [];
    for (const part of parts) {
      const c = String(part || "").trim();
      if (!c) continue;
      // Data rows sometimes jammed as: | a | b | c | | d | e | f |
      // Split on empty-cell boundaries between consecutive pipes
      const subParts = c.split(/\|\s*\|/).map(s => s.trim()).filter(Boolean);
      if (subParts.length > 1) {
        for (const sp of subParts) {
          let chunk = sp;
          if (!chunk.startsWith("|")) chunk = "|" + chunk;
          if (!chunk.endsWith("|")) chunk = chunk + "|";
          const cells = splitTableCells(chunk);
          if (cells.length) rows.push(cells);
        }
      } else {
        const cells = splitTableCells(c);
        if (cells.length) rows.push(cells);
      }
    }
    return rows.length ? rows : [splitTableCells(t)];
  };
  const isTableLine = (line) => {
    const t = String(line || "").trim();
    if (!t.includes("|")) return false;
    const pipes = (t.match(/\|/g) || []).length;
    if (pipes < 2) return false;
    if (/^\|/.test(t) || /\|\s*$/.test(t)) return true;
    if (pipes >= 3) return true;
    return false;
  };
  const flushTable = () => {
    if (!tableRows.length) return;
    // Normalize: drop pure separator rows, note header, and chunk oversized rows
    const preliminary = [];
    let sawSeparatorAfterFirst = false;
    for (let i = 0; i < tableRows.length; i++) {
      if (isSeparatorRow(tableRows[i])) {
        if (preliminary.length === 1) sawSeparatorAfterFirst = true;
        continue;
      }
      if (tableRows[i].every(c => !String(c).trim())) continue;
      preliminary.push(tableRows[i]);
    }
    if (!preliminary.length) { tableRows = []; return; }

    // Prefer column count from the first row (header) when a separator was present
    let colCount = preliminary[0].length;
    if (!sawSeparatorAfterFirst) {
      // Heuristic: pick the most common positive length among short rows
      const counts = {};
      preliminary.forEach(r => {
        const n = r.filter(c => String(c).trim()).length || r.length;
        if (n >= 2 && n <= 8) counts[n] = (counts[n] || 0) + 1;
      });
      const best = Object.keys(counts).map(Number).sort((a, b) => counts[b] - counts[a] || a - b)[0];
      if (best) colCount = best;
    }
    colCount = Math.max(2, colCount || 2);

    const cleaned = [];
    preliminary.forEach(cells => {
      // Split a jammed row that is a multiple of colCount into several rows
      if (cells.length > colCount && cells.length % colCount === 0) {
        for (let i = 0; i < cells.length; i += colCount) {
          cleaned.push(cells.slice(i, i + colCount));
        }
        return;
      }
      // Also split when extra empty cells act as row delimiters
      if (cells.length > colCount) {
        const chunks = [];
        let buf = [];
        for (let i = 0; i < cells.length; i++) {
          const val = cells[i];
          if (!String(val).trim() && buf.length >= colCount) {
            chunks.push(buf.slice(0, colCount));
            buf = buf.slice(colCount);
            // skip this empty delimiter cell
            continue;
          }
          buf.push(val);
          if (buf.length === colCount) {
            chunks.push(buf);
            buf = [];
          }
        }
        if (buf.length) {
          while (buf.length < colCount) buf.push("");
          chunks.push(buf.slice(0, colCount));
        }
        if (chunks.length > 1) {
          chunks.forEach(ch => cleaned.push(ch));
          return;
        }
      }
      cleaned.push(cells);
    });

    if (!cleaned.length) { tableRows = []; return; }
    const headerIdx = 0;
    const pad = (cells) => {
      const next = cells.slice(0, colCount);
      while (next.length < colCount) next.push("");
      return next;
    };

    // Detect academic table label from first header cell (e.g. "Table C.1", "Table 3.2: Title")
    let tableCaption = "";
    let headerCells = pad(cleaned[headerIdx] || []);
    const firstCell = String(headerCells[0] || "").trim();
    const labelMatch = firstCell.match(/^(?:Table|Tbl\.?)\s*([\d.A-Za-z]+)(?:\s*[:.\-–—]\s*(.*))?$/i);
    if (labelMatch && headerCells.length >= 2) {
      // First column is the table id; remaining header cells are column titles
      const id = labelMatch[1];
      const restTitle = (labelMatch[2] || "").trim();
      const extraTitles = headerCells.slice(1).map(c => String(c).trim()).filter(Boolean);
      const captionTitle = restTitle || extraTitles.join(" / ");
      tableCaption = `Table ${id}${captionTitle ? ": " + captionTitle : ""}`;
      // If the first cell was only "Table C.1" and the rest are real column headers, drop id from header row
      if (!restTitle && extraTitles.length) {
        headerCells = headerCells.slice(1);
        while (headerCells.length < colCount - 1) headerCells.push("");
        // shrink colCount for data rows consistency when we dropped the id column
        // Keep original colCount; pad data rows as before — only adjust displayed header
      }
    } else if (labelMatch && headerCells.length === 1) {
      tableCaption = `Table ${labelMatch[1]}${labelMatch[2] ? ": " + labelMatch[2] : ""}`;
    }

    let html = "";
    if (tableCaption) {
      html += `<p class="table-caption" style="font-family:Inter,sans-serif;font-weight:700;font-size:13px;color:#0f172a;margin:14px 0 8px;text-align:left">${inline(tableCaption)}</p>`;
    }
    html += '<div class="tp-table-wrap"><table class="tp-table"><thead>';
    cleaned.forEach((cells, ri) => {
      let row = pad(cells);
      if (ri === headerIdx && tableCaption && labelMatch && !labelMatch[2] && pad(cleaned[headerIdx]).length >= 2) {
        // Show column headers without repeating the Table id in the first th when caption already carries it
        row = pad(cleaned[headerIdx]).slice(1);
        while (row.length < Math.max(1, colCount - 1)) row.push("");
      }
      if (ri === headerIdx) {
        html += "<tr>" + row.map(c => `<th>${inline(c)}</th>`).join("") + "</tr></thead><tbody>";
      } else {
        // If we dropped the id column from the header, also drop first data cell when it is a bare row index matching table style
        let dataRow = row;
        if (tableCaption && labelMatch && !labelMatch[2] && pad(cleaned[headerIdx]).length >= 2 && dataRow.length === colCount) {
          // keep all data cells — row index is useful
          dataRow = row;
        }
        html += "<tr>" + dataRow.map(c => `<td>${inline(c)}</td>`).join("") + "</tr>";
      }
    });
    if (headerIdx >= 0) html += "</tbody>";
    else html += "</thead><tbody></tbody>";
    html += "</table></div>";
    out.push(html);
    tableRows = [];
  };
  for (let i = 0; i < lines.length; i++) {
    const rawLine = lines[i];
    const line = rawLine.trim();
    if (!line) {
      let look = i + 1;
      while (look < lines.length && !lines[look].trim()) look++;
      const nextLine = look < lines.length ? lines[look].trim() : "";
      const nextIsList = /^\d+[.)]\s+\S/.test(nextLine) || /^[-*+]\s+\S/.test(nextLine);
      if (listItems.length && nextIsList) continue;
      flushParagraph();
      flushList();
      flushTable();
      continue;
    }
    if (isTableLine(line)) {
      flushParagraph();
      flushList();
      expandJammedTableLine(line).forEach(row => tableRows.push(row));
      continue;
    }
    if (tableRows.length) flushTable();

    // Accept # through ######; map to h1–h3 so raw hashes never appear
    let m = line.match(/^(#{1,6})\s+(.+)$/);
    if (m) {
      flushParagraph(); flushList();
      const level = Math.min(3, m[1].length);
      out.push(`<h${level}>${inline(m[2])}</h${level}>`);
      continue;
    }
    // Safety: strip any leftover leading hashes that slipped through
    m = line.match(/^#{1,6}\s*(.+)$/);
    if (m && m[1].trim()) {
      flushParagraph(); flushList();
      out.push(`<h3>${inline(m[1].trim())}</h3>`);
      continue;
    }
    m = line.match(/^\*\*\s*(\d+\.\d+(?:\.\d+)?\s+.+?)\s*\*\*$/);
    if (m) { flushParagraph(); flushList(); out.push(`<h3>${inline(m[1])}</h3>`); continue; }
    m = line.match(/^(\d+\.\d+(?:\.\d+)?)[.)]?\s+(.+)$/);
    if (m && (m[2].length < 160) && !/^\*\*/.test(m[2])) {
      flushParagraph(); flushList(); out.push(`<h3>${inline(m[1] + " " + m[2])}</h3>`); continue;
    }
    if (/^chapter\s+(?:\d+|[ivxlcdm]+|one|two|three|four|five|six|seven|eight|nine|ten)\b/i.test(line)) {
      flushParagraph(); flushList(); out.push(`<h1>${inline(line.replace(/^\*\*|\*\*$/g, ""))}</h1>`); continue;
    }
    // Promote bare / bold end-matter titles to h2 so TOC page sync can assign distinct pages
    {
      const bareEnd = line.replace(/^\*\*|\*\*$/g, "").trim();
      if (/^(conclusion|conclusions|summary|recommendations?|references?|bibliography|works cited|appendices|appendix)(?:\s+and\s+recommendations?)?$/i.test(bareEnd)) {
        flushParagraph(); flushList();
        out.push(`<h2>${inline(bareEnd)}</h2>`);
        continue;
      }
    }
    if (/^[A-Za-zΑ-ω][A-Za-z0-9Α-ω₀-₉]*\s*=\s*.{2,120}$/.test(line) && !/[.?!]$/.test(line) && line.length < 140) {
      flushParagraph(); flushList();
      out.push(`<p style="text-align:center;font-family:Merriweather,Georgia,serif">${inline(line)}</p>`);
      continue;
    }
    m = line.match(/^\s*(\d+)[.)]\s+(.+)$/);
    if (m || /^[-*+]\s+/.test(line)) {
      flushParagraph();
      const type = m ? "ol" : "ul";
      if (listType && listType !== type) flushList();
      listType = type;
      listItems.push(m ? m[2] : line.replace(/^[-*+]\s+/, ""));
      continue;
    }
    flushList();
    paragraph.push(line.replace(/^>\s?/, ""));
  }
  flushParagraph();
  flushList();
  flushTable();
  return out.join("\n");
}

// FIXED: no double append
function paginateContent(html) {
  const measureWrapper = document.createElement('div');
  measureWrapper.style.position = 'absolute';
  measureWrapper.style.left = '-99999px';
  measureWrapper.style.top = '-99999px';
  document.body.appendChild(measureWrapper);

  const measurePage = document.createElement('div');
  measurePage.style.width = '794px';
  measurePage.style.boxSizing = 'border-box';
  measurePage.style.fontFamily = "'Merriweather', serif";
  measurePage.style.fontSize = '15px';
  measurePage.style.lineHeight = '1.82';
  measurePage.style.padding = '0';

  const measureBody = document.createElement('div');
  measureBody.style.height = `${1056 - 140}px`;
  measureBody.style.overflow = 'hidden';
  measureBody.style.boxSizing = 'border-box';

  const measureContent = document.createElement('div');
  measureContent.style.width = '100%';
  measureContent.style.boxSizing = 'border-box';
  measureContent.style.fontFamily = "'Merriweather', serif";
  measureContent.style.fontSize = '15px';
  measureContent.style.lineHeight = '1.82';

  measureBody.appendChild(measureContent);
  measurePage.appendChild(measureBody);
  measureWrapper.appendChild(measurePage);

  const temp = document.createElement('div');
  temp.innerHTML = html;
  const blocks = Array.from(temp.children).map(n => n.cloneNode(true));
  const pages = [];
  measureContent.innerHTML = '';

  const fits = () => measureContent.scrollHeight <= measureBody.clientHeight + 0.5;

  const testAppend = node => {
    measureContent.appendChild(node);
    const ok = fits();
    if (!ok) measureContent.removeChild(node);
    return ok;
  };

  for (let i = 0; i < blocks.length; i++) {
    let node = blocks[i];

    if (node.nodeType === 3) {
      if (!node.textContent.trim()) continue;
      const p = document.createElement('p');
      p.innerHTML = node.textContent.trim();
      node = p;
    }

    const clone = node.cloneNode(true);
    const headingLabel = (clone.textContent || "").trim();
    const isTocRow = (clone.classList && clone.classList.contains("toc-row")) || /\btoc-row\b/.test(clone.className||"");
    const isMajorPageHeading = !isTocRow && /^\s*(cover\s*page|title\s*page|certification|declaration|dedication|acknowledg(?:e)?ments?|abstract|table of contents|list of (?:tables|figures|abbreviations|symbols)|preface|foreword|chapter\s+(?:one|i|1)\b)/i.test(headingLabel);
    if (isMajorPageHeading && measureContent.childNodes.length > 0) {
      pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
      measureContent.innerHTML = '';
    }

    const isSectionHeading = /^H[1-3]$/.test(clone.tagName || "");
    if (isSectionHeading && i + 1 < blocks.length) {
      const nextBlock = blocks[i + 1].cloneNode(true);
      const pair = document.createDocumentFragment();
      pair.appendChild(clone.cloneNode(true));
      pair.appendChild(nextBlock);
      measureContent.appendChild(pair);
      if (fits()) { i++; continue; }
      measureContent.removeChild(measureContent.lastChild);
      measureContent.removeChild(measureContent.lastChild);
      if (measureContent.childNodes.length > 0) {
        pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
        measureContent.innerHTML = '';
      }
      const retryPair = document.createDocumentFragment();
      retryPair.appendChild(clone.cloneNode(true));
      retryPair.appendChild(nextBlock.cloneNode(true));
      measureContent.appendChild(retryPair);
      if (fits()) { i++; continue; }
      measureContent.removeChild(measureContent.lastChild);
      measureContent.removeChild(measureContent.lastChild);
    }

    if (testAppend(clone.cloneNode(true))) {
      continue;
    }

    if (measureContent.childNodes.length > 0) {
      pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
      measureContent.innerHTML = '';
    }

    if (testAppend(clone.cloneNode(true))) {
      continue;
    }

    const text = (clone.textContent || '').trim();
    if (!text) continue;
    const words = text.split(/\s+/);
    let buffer = '';

    for (let w = 0; w < words.length; w++) {
      const tryText = buffer ? (buffer + ' ' + words[w]) : words[w];
      const testP = document.createElement('p');
      testP.textContent = tryText;

      if (testAppend(testP.cloneNode(true))) {
        buffer = tryText;
      } else {
        if (buffer) {
          const toAppend = document.createElement('p');
          toAppend.textContent = buffer;
          measureContent.appendChild(toAppend);
        } else {
          const forced = document.createElement('p');
          forced.textContent = words[w];
          measureContent.appendChild(forced);
          w++;
        }

        if (!fits()) {
          pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
          measureContent.innerHTML = '';
        }

        buffer = (w < words.length) ? words[w] : '';
      }

      if (w === words.length - 1 && buffer) {
        const toAppend = document.createElement('p');
        toAppend.textContent = buffer;
        if (!testAppend(toAppend.cloneNode(true))) {
          pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
          measureContent.innerHTML = '';
          measureContent.appendChild(toAppend);
        } else {
          measureContent.appendChild(toAppend);
        }
        buffer = '';
      }
    }
  }

  if (measureContent.childNodes.length > 0) {
    pages.push(Array.from(measureContent.childNodes).map(n => n.cloneNode(true)));
    measureContent.innerHTML = '';
  }

  const pagesHTML = pages.map(pn => {
    const wrapper = document.createElement('div');
    pn.forEach(n => wrapper.appendChild(n.cloneNode(true)));
    return wrapper.innerHTML;
  });

  document.body.removeChild(measureWrapper);
  return pagesHTML;
}

function romanNumber(num){
  const vals=[[1000,"m"],[900,"cm"],[500,"d"],[400,"cd"],[100,"c"],[90,"xc"],[50,"l"],[40,"xl"],[10,"x"],[9,"ix"],[5,"v"],[4,"iv"],[1,"i"]];
  let out=""; for(const [v,s] of vals){while(num>=v){out+=s;num-=v;}} return out;
}
function isPreliminaryLabel(label){
  const t = String(label||"").trim().toLowerCase();
  return /^(cover|title\s*page|certification|declaration|dedication|acknowledg(e)?ments?|abstract|list of (tables|figures|abbreviations|symbols)|preface|foreword|table of contents|contents)\b/.test(t)
    || /\b(certification|declaration|dedication|acknowledg(e)?ments?|abstract)\b/.test(t);
}
function isEndMatterLabel(label){
  // Whole-title match only. Do NOT match the word "conclusion" inside a longer chapter heading.
  const t = String(label||"").trim().toLowerCase()
    .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\s*/gi, " ")
    .replace(/\s+/g, " ")
    .trim();
  return /^(conclusions?|summary|recommendations?|references?|bibliography|works cited|appendices|appendix)(?:\s+and\s+recommendations?)?$/.test(t);
}
function isStrictEndMatterTitle(label){
  const t = String(label||"").trim().toLowerCase()
    .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\s*/gi, " ")
    .replace(/^\d+(?:\.\d+)*[.)]?\s+/, "")
    .replace(/\s+/g, " ")
    .trim();
  return /^(conclusions?|summary|recommendations?|references?|bibliography|works cited|appendices|appendix)$/.test(t);
}
function splitJammedEndMatterLabel(label){
  const cleaned = String(label||"")
    .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\b/gi, " ")
    .replace(/\s+/g, " ")
    .trim();
  if (/^conclusions?\s+and\s+recommendations?$/i.test(cleaned)) {
    return ["Conclusion", "Recommendations"];
  }
  const found = [];
  const re = /\b(conclusions?|recommendations?|references?|bibliography|works\s+cited|appendices|appendix|summary)\b/gi;
  let m;
  while ((m = re.exec(cleaned)) !== null) {
    const low = m[1].toLowerCase().replace(/\s+/g, " ");
    let canon = m[1];
    if (low.startsWith("conclusion")) canon = "Conclusion";
    else if (low.startsWith("recommendation")) canon = "Recommendations";
    else if (low === "references") canon = "References";
    else if (low === "bibliography") canon = "Bibliography";
    else if (low === "works cited") canon = "Works Cited";
    else if (low.startsWith("append")) canon = "Appendices";
    else if (low === "summary") canon = "Summary";
    if (!found.includes(canon)) found.push(canon);
  }
  if (found.length >= 2) return found;
  return cleaned ? [cleaned] : [];
}
function prelimOrder(label){
  const t = String(label||"").trim().toLowerCase();
  if (/cover|title\s*page/.test(t)) return 0;
  if (/certification/.test(t)) return 1;
  if (/declaration/.test(t)) return 2;
  if (/dedication/.test(t)) return 3;
  if (/acknowledg/.test(t)) return 4;
  if (/abstract/.test(t)) return 5;
  if (/table of contents|^contents$/.test(t)) return 6;
  if (/list of tables/.test(t)) return 7;
  if (/list of figures/.test(t)) return 8;
  if (/list of (abbreviations|symbols)/.test(t)) return 9;
  if (/preface|foreword/.test(t)) return 10;
  return 20;
}
function endMatterOrder(label){
  const t = String(label||"").trim().toLowerCase();
  if (/^summary\b/.test(t)) return 1;
  if (/conclusion/.test(t)) return 2;          // overall conclusions of the whole document
  if (/recommendations?/.test(t)) return 3;
  if (/references?|bibliography|works cited/.test(t)) return 4;  // aggregated references
  if (/append/.test(t)) return 5;
  return 10;
}
const PRELIM_PATTERNS = [
  {re:/cover\s*page/i, label:"Cover Page"},
  {re:/certification(?:\s*\/\s*approval)?/i, label:"Certification / Approval"},
  {re:/declaration/i, label:"Declaration"},
  {re:/dedication/i, label:"Dedication"},
  {re:/acknowledg(?:e)?ments?/i, label:"Acknowledgements"},
  {re:/abstract/i, label:"Abstract"},
  {re:/list of tables/i, label:"List of Tables"},
  {re:/list of figures/i, label:"List of Figures"},
  {re:/list of abbreviations/i, label:"List of Abbreviations"},
  {re:/list of symbols/i, label:"List of Symbols"}
];
const END_PATTERNS = [
  {re:/conclusion(?:\s+and\s+recommendations?)?/i, label:"Conclusion"},
  {re:/recommendations?/i, label:"Recommendations"},
  {re:/references?/i, label:"References"},
  {re:/bibliography/i, label:"Bibliography"},
  {re:/works cited/i, label:"Works Cited"},
  {re:/appendices?/i, label:"Appendices"}
];
function splitKnownItems(raw, patterns){
  const found = [];
  const used = new Set();
  for (const p of patterns) {
    if (p.re.test(raw) && !used.has(p.label.toLowerCase())) {
      found.push({label:p.label, page:""});
      used.add(p.label.toLowerCase());
    }
  }
  return found;
}
function stripTocMarkdownNoise(label){
  // Groq sometimes returns TOC drafts as markdown headings (## Chapter 1...).
  // Those must not appear as a second, page-less TOC block.
  return String(label || "")
    .replace(/^\s*#{1,6}\s+/, "")
    .replace(/^\s*\*\*\s*/, "")
    .replace(/\s*\*\*\s*$/, "")
    .replace(/^\s*[`*_]+|[`*_]+\s*$/g, "")
    .replace(/\s+/g, " ")
    .trim();
}
function normalizeTocDedupeKey(label){
  return stripTocMarkdownNoise(label)
    .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\b/gi, "")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();
}
function parseTocLine(line){
  let page = "", label = String(line || "");
  // Drop markdown heading markers before any other parsing so "## Chapter 1"
  // and "Chapter 1  ........  1" collapse to the same entry.
  label = stripTocMarkdownNoise(label);
  // Ignore cover-page fill-in blanks so they never pollute the TOC
  if (/_{4,}/.test(label) || /Institution\s*\/\s*University.*Faculty/i.test(label)) {
    return { label: "", page: "" };
  }
  // Preliminary-page TOCs commonly prefix entries with Roman numerals (i. Abstract).
  // Move that numeral into the page-number column instead of displaying it as part of the title.
  const leadingRoman = label.match(/^\s*([ivxlcdm]+)[.)]\s+(.+)$/i);
  if (leadingRoman && isPreliminaryLabel(leadingRoman[2])) {
    return { label: stripTocMarkdownNoise(leadingRoman[2]), page: leadingRoman[1].toLowerCase() };
  }
  // Prefer the last leader+page on the line so a polluted
  // "Conclusion ...... 17 Recommendations ...... 18" still yields page 18
  // while the label is left for splitJammedEndMatterLabel to expand.
  const allLeaders = [...String(label).matchAll(/(?:\.{2,}|…+)\s*([ivxlcdm]+|\d+)\b/gi)];
  if (allLeaders.length) {
    page = allLeaders[allLeaders.length - 1][1].trim();
    label = String(label)
      .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\b/gi, " ")
      .replace(/\s+/g, " ")
      .trim();
  } else {
    const match = label.match(/^(.*?)(?:\s*\.{2,}|\s{2,}|\t+)([ivxlcdm]+|\d+)\s*$/i);
    if (match) { label = match[1].replace(/[\s.]+$/,"").trim(); page = match[2].trim(); }
    else {
      const tail = label.match(/^(.*?)\s+([ivxlcdm]+|\d+)\s*$/i);
      if (tail && tail[1].length > 3) { label = tail[1].replace(/[\s.]+$/,"").trim(); page = tail[2].trim(); }
    }
  }
  return {label: stripTocMarkdownNoise(label.replace(/[\s.]+$/,"").trim()), page};
}
/** Split a jammed LOF string (multiple Fig./Figure entries on one line) into separate entries. */
function splitFigureEntries(line){
  const text = String(line || "").trim();
  if (!text) return [];
  // Split before each Fig./Figure token so "Fig. 1.1: ... 6 Fig. 1.2: ..." becomes separate items
  const parts = text.split(/(?=(?:Fig\.?|Figure)\s*[\d.]+)/i).map(s => s.trim()).filter(Boolean);
  if (parts.length <= 1) {
    if (/^(?:Fig\.?|Figure)\s*[\d.]+/i.test(text)) {
      return [parseTocLine(text)];
    }
    return [];
  }
  const results = [];
  for (const part of parts) {
    // Leading "List of Figures" glued to the first figure
    if (/^list of figures\b/i.test(part)) {
      results.push({ label: "List of Figures", page: "" });
      const rest = part.replace(/^list of figures\b[:\s.]*/i, "").trim();
      if (rest && /^(?:Fig\.?|Figure)\s*[\d.]+/i.test(rest)) {
        results.push(parseTocLine(rest));
      }
      continue;
    }
    if (/^(?:Fig\.?|Figure)\s*[\d.]+/i.test(part)) {
      results.push(parseTocLine(part));
    }
  }
  return results;
}
function isFigureLabel(label){
  return /^(?:Fig\.?|Figure)\s*[\d.]+/i.test(String(label || "").trim());
}
function isTableLabel(label){
  return /^(?:Table|Tbl\.?)\s*[\d.A-Za-z]+/i.test(String(label || "").trim());
}
/** Build TOC rows from the same plain-text source Edit uses (one title per line, optional ...... page). */
function formatTOCHTMLFromPlain(plainText, options){
  const showHeading = !options || options.showHeading !== false;
  const prelim = [], body = [], end = [], figures = [], tables = [];
  const seen = new Map(); // key -> entry object (so we can upgrade a page-less row)
  const push = (entry) => {
    let label = stripTocMarkdownNoise(entry.label || "");
    if (!label) return;
    const jammed = splitJammedEndMatterLabel(label);
    if (jammed.length >= 2) {
      // Prefer expandJammedTocText so each title keeps its own page from the line.
      const expanded = expandJammedTocText(
        entry.page ? `${label}  ........  ${entry.page}` : label
      );
      expanded.split(/\n/).forEach(line => {
        const parsed = parseTocLine(line.trim());
        if (parsed.label) push({ label: parsed.label, page: parsed.page || "" });
      });
      return;
    }
    const bare = label
      .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\b/gi, "")
      .replace(/^\d+(?:\.\d+)*\.?\s+/, "")
      .replace(/\s+/g, " ")
      .trim();
    if (/^conclusion\s+and\s+recommendations?$/i.test(bare)) {
      push({label:"Conclusion", page:""});
      push({label:"Recommendations", page:""});
      return;
    }
    if (isEndMatterLabel(bare) || isStrictEndMatterTitle(bare)) label = bare;
    const key = normalizeTocDedupeKey(label);
    if (!key) return;
    const page = entry.page || "";
    if (seen.has(key)) {
      // Same title already present: keep/upgrade the one that has a page number.
      const existing = seen.get(key);
      if (!existing.page && page) existing.page = page;
      // Prefer the cleaner non-markdown label when both exist.
      if (label && !/^#/.test(label) && existing.label !== label && label.length <= existing.label.length) {
        existing.label = label;
      }
      return;
    }
    const final = {label, page};
    seen.set(key, final);
    if (isFigureLabel(label)) figures.push(final);
    else if (isTableLabel(label)) tables.push(final);
    else if (isPreliminaryLabel(label)) prelim.push(final);
    else if (isEndMatterLabel(label) || isStrictEndMatterTitle(label)) end.push(final);
    else body.push(final);
  };

  expandJammedTocText(plainText || "").split(/\n/).forEach(line => {
    const t = line.trim();
    if (!t || /^table of contents$/i.test(t)) return;
    const parsed = parseTocLine(t);
    if (parsed.label) push({ label: parsed.label, page: parsed.page || "" });
  });

  // Fill preliminary pages from live prelim cards when missing (does not touch end-matter).
  try {
    const info = getPreliminaryPageInfo();
    prelim.forEach(entry => {
      const key = entry.label.toLowerCase();
      const alt = key.replace(/\s*\/\s*approval/, "").replace(/s$/, "");
      const actualPage = info.map[key] ?? info.map[alt] ?? info.map[key.replace(/\s*\/.*$/, "")];
      if (actualPage != null) entry.page = actualPage;
      else if (!entry.page) entry.page = "";
    });
  } catch (e) { /* prelim may not be mounted */ }

  figures.sort((a,b) => {
    const ma = String(a.label).match(/(\d+)\.(\d+)/);
    const mb = String(b.label).match(/(\d+)\.(\d+)/);
    if (ma && mb) {
      const ca = parseInt(ma[1],10), cb = parseInt(mb[1],10);
      if (ca !== cb) return ca - cb;
      return parseInt(ma[2],10) - parseInt(mb[2],10);
    }
    return a.label.localeCompare(b.label);
  });

  // Canonical academic end-matter order (Conclusion → Recommendations → References → Appendices)
  // regardless of the order the AI / stored TOC listed them.
  end.sort((a, b) => endMatterOrder(a.label) - endMatterOrder(b.label));
  prelim.sort((a, b) => prelimOrder(a.label) - prelimOrder(b.label));

  // Sort table labels (Table 1.1, Table C.1, etc.)
  tables.sort((a,b) => {
    const ma = String(a.label).match(/([A-Za-z]?)\s*(\d+)(?:\.(\d+))?/);
    const mb = String(b.label).match(/([A-Za-z]?)\s*(\d+)(?:\.(\d+))?/);
    if (ma && mb) {
      const ca = parseInt(ma[2],10), cb = parseInt(mb[2],10);
      if (ca !== cb) return ca - cb;
      return parseInt(ma[3]||"0",10) - parseInt(mb[3]||"0",10);
    }
    return a.label.localeCompare(b.label);
  });

  const ordered = [];
  const pageOfList = (label) => {
    const found = prelim.find(entry => entry.label.toLowerCase() === label.toLowerCase());
    return found && found.page ? found.page : "";
  };
  let figuresInserted = false;
  let tablesInserted = false;
  for (const entry of prelim) {
    // Skip bare "List of Tables/Figures" headers here; we inject them with entries
    if (/^list of (tables|figures)$/i.test(entry.label)) continue;
    ordered.push(entry);
  }
  // Always place List of Tables then List of Figures after other prelims (before chapters)
  if (tables.length || pageOfList("List of Tables")) {
    ordered.push({ label: "List of Tables", page: pageOfList("List of Tables") });
    ordered.push(...tables);
    tablesInserted = true;
  }
  if (figures.length || pageOfList("List of Figures")) {
    ordered.push({ label: "List of Figures", page: pageOfList("List of Figures") });
    ordered.push(...figures);
    figuresInserted = true;
  }
  ordered.push(...body, ...end);
  const rows = [];
  if (showHeading) rows.push({heading:true, label:"TABLE OF CONTENTS", page:""});
  rows.push(...ordered);
  return rows.map(r => r.heading
    ? `<h2 style="font-weight:800;text-align:left;margin:0 0 20px">${escapeHTML(r.label)}</h2>`
    : `<div class="toc-row"><span class="toc-label">${escapeHTML(r.label)}</span><span class="toc-leader"></span><span class="toc-page">${escapeHTML(r.page)}</span></div>`
  ).join("");
}

function formatTOCHTML(bodyHtml, options){
  // Prefer the plain-text path (same source as Edit) whenever we can recover lines.
  const plain = expandJammedTocText(tocRawToPlainText(bodyHtml));
  if (plain && plain.split(/\n/).filter(l => l.trim()).length >= 1) {
    return formatTOCHTMLFromPlain(plain, options);
  }
  const showHeading = !options || options.showHeading !== false;
  const temp = document.createElement("div");
  temp.innerHTML = bodyHtml;
  const prelim = [], body = [], end = [], figures = [], tables = [];
  const seen = new Map();
  const push = (entry) => {
    let label = stripTocMarkdownNoise(entry.label || "");
    if (!label) return;
    // Repair jammed rows — keep each title's own page from expandJammedTocText.
    const jammed = splitJammedEndMatterLabel(label);
    if (jammed.length >= 2) {
      const expanded = expandJammedTocText(
        entry.page ? `${label}  ........  ${entry.page}` : label
      );
      expanded.split(/\n/).forEach(line => {
        const parsed = parseTocLine(line.trim());
        if (parsed.label) push({ label: parsed.label, page: parsed.page || "" });
      });
      return;
    }
    const bare = label
      .replace(/\s*(?:\.{2,}|…+)\s*[ivxlcdm\d]+\b/gi, "")
      .replace(/^\d+(?:\.\d+)*\.?\s+/, "")
      .replace(/\s+/g, " ")
      .trim();
    // "Conclusion and Recommendations" → two end-matter rows
    if (/^conclusion\s+and\s+recommendations?$/i.test(bare)) {
      push({label:"Conclusion", page:""});
      push({label:"Recommendations", page:""});
      return;
    }
    // Strip leading chapter-style numbers and leftover leaders from pure end-matter labels
    if (isEndMatterLabel(bare) || isStrictEndMatterTitle(bare)) label = bare;
    const key = normalizeTocDedupeKey(label);
    if (!key) return;
    const page = entry.page || "";
    if (seen.has(key)) {
      const existing = seen.get(key);
      if (!existing.page && page) existing.page = page;
      return;
    }
    const final = {label, page};
    seen.set(key, final);
    if (isFigureLabel(label)) figures.push(final);
    else if (isTableLabel(label)) tables.push(final);
    else if (isPreliminaryLabel(label)) prelim.push(final);
    else if (isEndMatterLabel(label) || isStrictEndMatterTitle(label)) end.push(final);
    else body.push(final);
  };
  // Prefer already-structured TOC rows (from List of Figures refresh)
  const structuredRows = [...temp.querySelectorAll(".toc-row")];
  if (structuredRows.length) {
    structuredRows.forEach(row => {
      const labelEl = row.querySelector(".toc-label");
      const pageEl = row.querySelector(".toc-page");
      const label = (labelEl ? labelEl.textContent : row.textContent || "").trim();
      const page = (pageEl ? pageEl.textContent : "").trim();
      if (label) push({ label, page });
    });
    [...temp.querySelectorAll("h2")].forEach(h => {
      const t = (h.textContent || "").trim();
      if (t && !/^table of contents$/i.test(t)) push({ label: t, page: "" });
    });
  } else {
    // Read only actual line nodes. Selecting every ancestor div duplicated all
    // descendant TOC text and caused headings/page numbers to be mis-parsed.
    [...temp.querySelectorAll("p,li,h1,h2,h3,div")].filter(node => {
      return ![...node.children].some(child => /^(P|LI|H1|H2|H3|DIV)$/.test(child.tagName));
    }).forEach(node => {
      let line = (node.textContent || "").trim();
      if (!line) return;
      if (/^table of contents$/i.test(line)) return;
      line = line.replace(/^[-*•]+\s*/, "");
      // Jammed List-of-Figures block: one paragraph with many "Fig. x.y: … page" entries
      const figHits = splitFigureEntries(line);
      if (figHits.length >= 1 && (figHits.length >= 2 || isFigureLabel(figHits[0].label) || /list of figures/i.test(line))) {
        figHits.forEach(push);
        if (!/[Cc]hapter\s+\d/.test(line) && figHits.some(f => isFigureLabel(f.label))) return;
      }
      // Jammed preliminary block (many titles in one string, no page numbers)
      const prelimHits = splitKnownItems(line, PRELIM_PATTERNS);
      if (prelimHits.length >= 3) {
        prelimHits.forEach(push);
        return;
      }
      const parsed = parseTocLine(line);
      if (!parsed.label) return;
      // If a single line still contains multiple known end-matter titles, split them
      const endHits = splitKnownItems(parsed.label, END_PATTERNS);
      if (endHits.length >= 2 && parsed.label.length > 40) {
        endHits.forEach(e => push({label:e.label, page:parsed.page}));
        return;
      }
      push({label:parsed.label, page:parsed.page});
    });
  }
  prelim.sort((a,b) => prelimOrder(a.label) - prelimOrder(b.label) || a.label.localeCompare(b.label));
  end.sort((a,b) => endMatterOrder(a.label) - endMatterOrder(b.label) || a.label.localeCompare(b.label));
  // Stable figure order by chapter.figure number when possible
  figures.sort((a,b) => {
    const ma = String(a.label).match(/(\d+)\.(\d+)/);
    const mb = String(b.label).match(/(\d+)\.(\d+)/);
    if (ma && mb) {
      const ca = parseInt(ma[1],10), cb = parseInt(mb[1],10);
      if (ca !== cb) return ca - cb;
      return parseInt(ma[2],10) - parseInt(mb[2],10);
    }
    return a.label.localeCompare(b.label);
  });
  // Fill missing preliminary page numbers from the rendered preliminary pages
  try {
    const info = getPreliminaryPageInfo();
    prelim.forEach(entry => {
      const key = entry.label.toLowerCase();
      const alt = key.replace(/\s*\/\s*approval/, "").replace(/s$/, "");
      const actualPage = info.map[key] ?? info.map[alt] ?? info.map[key.replace(/\s*\/.*$/, "")];
      // Rendered pagination is authoritative; only retain an AI-supplied numeral
      // when the corresponding preliminary page is not present in the workspace.
      if (actualPage != null) entry.page = actualPage;
      else if (!entry.page) entry.page = "";
    });
  } catch (e) { /* preliminary pages may not be mounted yet */ }
  // Insert figure rows immediately after the "List of Figures" prelim title so the
  // LOF is arranged like List of Tables / chapters (one entry per row with page #).
  // Sort table labels (Table 1.1, Table C.1, etc.)
  tables.sort((a,b) => {
    const ma = String(a.label).match(/([A-Za-z]?)\s*(\d+)(?:\.(\d+))?/);
    const mb = String(b.label).match(/([A-Za-z]?)\s*(\d+)(?:\.(\d+))?/);
    if (ma && mb) {
      const ca = parseInt(ma[2],10), cb = parseInt(mb[2],10);
      if (ca !== cb) return ca - cb;
      return parseInt(ma[3]||"0",10) - parseInt(mb[3]||"0",10);
    }
    return a.label.localeCompare(b.label);
  });

  const ordered = [];
  const pageOfList = (label) => {
    const found = prelim.find(entry => entry.label.toLowerCase() === label.toLowerCase());
    return found && found.page ? found.page : "";
  };
  let figuresInserted = false;
  let tablesInserted = false;
  for (const entry of prelim) {
    // Skip bare "List of Tables/Figures" headers here; we inject them with entries
    if (/^list of (tables|figures)$/i.test(entry.label)) continue;
    ordered.push(entry);
  }
  // Always place List of Tables then List of Figures after other prelims (before chapters)
  if (tables.length || pageOfList("List of Tables")) {
    ordered.push({ label: "List of Tables", page: pageOfList("List of Tables") });
    ordered.push(...tables);
    tablesInserted = true;
  }
  if (figures.length || pageOfList("List of Figures")) {
    ordered.push({ label: "List of Figures", page: pageOfList("List of Figures") });
    ordered.push(...figures);
    figuresInserted = true;
  }
  ordered.push(...body, ...end);
  const rows = [];
  if (showHeading) rows.push({heading:true, label:"TABLE OF CONTENTS", page:""});
  rows.push(...ordered);
  return rows.map(r => r.heading
    ? `<h2 style="font-weight:800;text-align:left;margin:0 0 20px">${escapeHTML(r.label)}</h2>`
    : `<div class="toc-row"><span class="toc-label">${escapeHTML(r.label)}</span><span class="toc-leader"></span><span class="toc-page">${escapeHTML(r.page)}</span></div>`
  ).join("");
}

function getPreliminaryPageInfo(){
  const info = {nextRoman: 1, map: {}};
  const pre = document.querySelector('#chatArea .chat-msg[data-kind="preliminary"]');
  if (!pre) return info;
  const pages = [...pre.querySelectorAll('.pages-container > .a4-page')];
  info.nextRoman = pages.length; // cover is unnumbered; last numbered is length-1; next is length
  // The TOC is rendered as its own page group immediately after preliminary pages.
  info.map["table of contents"] = romanNumber(Math.max(1, info.nextRoman));
  info.map["contents"] = info.map["table of contents"];
  pages.forEach((page, idx) => {
    const num = idx === 0 ? "" : romanNumber(idx);
    const headings = [...page.querySelectorAll("h1,h2,h3,p,strong")]
      .map(el => (el.textContent || "").replace(/\s+/g, " ").trim().toLowerCase())
      .filter(h => h && h.length <= 80);
    const title = String(page.dataset.sectionTitle || "").replace(/\s+/g, " ").trim().toLowerCase();
    const matches = (re) => headings.some(h => re.test(h)) || (title && re.test(title));
    const assign = (label, re) => {
      if (!matches(re)) return;
      if (label && info.map[label.toLowerCase()] == null) info.map[label.toLowerCase()] = num;
    };
    if (idx === 0 || matches(/^(cover|title)\b/)) assign("cover page", /cover|title\s*page/);
    assign("certification / approval", /^certification\b/);
    assign("declaration", /^declaration\b/);
    assign("dedication", /^dedication\b/);
    assign("acknowledgements", /^acknowledg/);
    assign("abstract", /^abstract\b/);
    assign("list of tables", /^list of tables\b/);
    assign("list of figures", /^list of figures\b/);
    assign("list of abbreviations", /^list of abbreviations\b/);
    assign("list of symbols", /^list of symbols\b/);
  });
  // Do not guess page numbers for optional pages that were not actually generated.
  // A missing page remains blank in the TOC rather than being assigned a false Roman numeral.
  return info;
}
function removeTocFromPreliminary(text){
 const marker=/(^|\n)\s*(?:#{1,3}\s*)?(?:table of contents|contents)\s*(?:\n|$)/im;
 const match=marker.exec(text);return match?text.slice(0,match.index).trim():String(text||"").trim();
}
function packTocPages(rowsHtml){
  // Dedicated TOC packer: keep every entry together, never force a page
  // break on preliminary titles, and put the heading only on page 1.
  const temp = document.createElement("div");
  temp.innerHTML = rowsHtml;
  const rows = Array.from(temp.children);
  if (!rows.length) return ["<div class=\"toc-lines\"></div>"];
  const measureWrapper = document.createElement("div");
  measureWrapper.style.cssText = "position:absolute;left:-99999px;top:0;width:794px;";
  document.body.appendChild(measureWrapper);
  const page = document.createElement("div");
  page.style.cssText = "width:794px;box-sizing:border-box;font-family:Inter,sans-serif;font-size:15px;line-height:1.5;";
  const body = document.createElement("div");
  body.style.cssText = "height:860px;overflow:hidden;box-sizing:border-box;";
  const content = document.createElement("div");
  content.className = "toc-lines";
  body.appendChild(content);
  page.appendChild(body);
  measureWrapper.appendChild(page);
  const pages = [];
  const flush = () => {
    if (!content.childNodes.length) return;
    pages.push(content.innerHTML);
    content.innerHTML = "";
  };
  rows.forEach((row, i) => {
    content.appendChild(row.cloneNode(true));
    if (content.scrollHeight > body.clientHeight + 1) {
      content.removeChild(content.lastChild);
      flush();
      content.appendChild(row.cloneNode(true));
    }
  });
  flush();
  document.body.removeChild(measureWrapper);
  return pages.length ? pages : [rowsHtml];
}
function createA4Pages(htmlContent,totalWords,options={}){
  const kind=options.kind||"normal", startPage=Number(options.startPage||1);
  let pageBodies, totalPages;
  if (kind === "toc") {
    // Single source of truth with Edit: plain TOC lines (Title ...... page).
    // Do not invent end-matter pages here — use the numbers written on each line.
    const plainSource = options.plainToc != null
      ? String(options.plainToc)
      : tocRawToPlainText(htmlContent);
    const rowsHtml = formatTOCHTMLFromPlain(expandJammedTocText(plainSource), {showHeading: false});
    pageBodies = packTocPages(rowsHtml);
    totalPages = pageBodies.length || 1;
  } else {
    pageBodies = paginateContent(htmlContent);
    totalPages = pageBodies.length || 1;
  }
  let pagesHTML=`<div class="document-stats"><div><strong>${totalPages}</strong> Page${totalPages>1?'s':''} • <strong>${totalWords}</strong> Words</div><div><button class="copy-latest-btn" onclick="copyLatestText()">Copy All</button></div></div><div class="pages-container">`;
  pageBodies.forEach((bodyHtml,idx)=>{
    let label=String(startPage+idx);
    if(kind==="preliminary")label=idx===0?"":romanNumber(idx);
    if(kind==="toc"){
      const startRoman = Number(options.romanStart || getPreliminaryPageInfo().nextRoman || 1);
      label = romanNumber(startRoman + idx);
    }
    const pageKind=kind==="preliminary"?(idx===0?"cover-page":"preliminary-page"):(kind==="toc"?"toc-page":"body-page");
    let content = bodyHtml;
    if (kind === "toc") {
      const heading = idx === 0 ? `<h2 style="font-weight:800;text-align:left;margin:0 0 20px">TABLE OF CONTENTS</h2>` : "";
      content = `<div class="toc-lines">${heading}${content}</div>`;
    }
    pagesHTML+=`<div class="a4-page ${pageKind}"><div class="page-number">${label}</div><div class="a4-content">${content}</div></div>`;
  });
  return pagesHTML+"</div>";
}

document.addEventListener("contextmenu", (e) => { e.preventDefault(); });

/** Device-local guest session (not shared across devices). */
function getOrCreateDeviceId() {
  let id = localStorage.getItem("ms_device_id");
  if (!id) {
    id = "d_" + Math.random().toString(36).slice(2) + Date.now().toString(36);
    localStorage.setItem("ms_device_id", id);
  }
  return id;
}
function isGuestMode() {
  return localStorage.getItem("ms_mode") === "guest" || !!(currentUser && currentUser.is_guest);
}
function requireAccount(reason) {
  const msg = reason || "Create an account or log in to continue.";
  const go = confirm(msg + "\n\nOK = Sign in / Create account\nCancel = Stay as guest");
  if (go) window.location.href = "index.html#sign-in";
  return false;
}
function guardGuestDownload(e) {
  if (!isGuestMode()) return true;
  if (e) { e.preventDefault(); e.stopPropagation(); }
  requireAccount("Downloading documents requires an account. Create an account or log in to download Word/PDF files.");
  return false;
}
function guardGuestSettings(e) {
  if (!isGuestMode()) return true;
  if (e) { e.preventDefault(); e.stopPropagation(); }
  requireAccount("Settings are available after you create an account or log in.");
  return false;
}
async function ensureGuestSession() {
  const deviceId = getOrCreateDeviceId();
  localStorage.setItem("ms_mode", "guest");
  try {
    const res = await fetch(`${API_URL}/guest/session`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ device_id: deviceId })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || "Guest session failed");
    localStorage.setItem("user_id", String(data.user_id));
    localStorage.setItem("ms_guest_user_id", String(data.user_id));
    if (data.expires_at) localStorage.setItem("ms_guest_expires_at", data.expires_at);
    currentUser = data.user || { id: data.user_id, username: "Guest", is_guest: true };
    return String(data.user_id);
  } catch (err) {
    console.warn("Guest session error", err);
    // Offline fallback: local-only guest id (workflow server calls may fail until online)
    const localGuest = localStorage.getItem("ms_guest_user_id") || ("0");
    localStorage.setItem("ms_mode", "guest");
    return localGuest;
  }
}
async function claimGuestWork(realUserId) {
  const guestUid = localStorage.getItem("ms_guest_user_id");
  const deviceId = getOrCreateDeviceId();
  if (!guestUid || !realUserId) return;
  try {
    await fetch(`${API_URL}/guest/claim`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: Number(realUserId), guest_user_id: Number(guestUid), device_id: deviceId })
    });
  } catch (_) {}
  localStorage.removeItem("ms_guest_user_id");
  localStorage.removeItem("ms_guest_expires_at");
  localStorage.setItem("ms_mode", "user");
}
function applyGuestChrome() {
  const guest = isGuestMode();
  // Soft-label profile for guests
  if (guest) {
    const nameEl = document.getElementById("profileName");
    const emailEl = document.getElementById("profileEmail");
    if (nameEl && (!currentUser || currentUser.is_guest)) nameEl.innerText = "Guest";
    if (emailEl && (!currentUser || currentUser.is_guest)) emailEl.innerText = "Guest session · 4h on this device";
  }
  // Intercept settings links
  document.querySelectorAll("[onclick*='settings.html'], a[href*='settings.html']").forEach(el => {
    el.addEventListener("click", (e) => {
      if (isGuestMode()) guardGuestSettings(e);
    }, true);
  });
  // Intercept download buttons (merged bar + dashboard docs)
  document.addEventListener("click", (e) => {
    if (!isGuestMode()) return;
    const t = e.target.closest(".merged-download-btn, [data-download], a[download], #dashDocumentsList button, .download-word, .download-pdf");
    if (t) guardGuestDownload(e);
  }, true);
}

const MONKEY_SCOUT_TOUR_STEPS=[
  {title:"Welcome to Monkey Scout",text:"This is your workspace for creating, organising and editing academic research papers. Use this short walkthrough to learn where everything is.",target:"#dashboardHome"},
  {title:"Your Dashboard",text:"The Dashboard is your starting point. You can see your activity, saved work and quick actions from here.",target:"#dashboardBtn"},
  {title:"Start a New Project",text:"Tap New Project when you are ready to begin writing or generating a research paper. This opens your main writing workspace.",target:"#newChatBtn"},
  {title:"Prompt and Table of Contents",text:"Open Prompt / TOC to create your research prompt and its table of contents. Your generated prompt and five-character prompt code appear here.",target:"#promptTocBtn"},
  {title:"Generate your Table of Contents",text:"After creating your prompt, copy its five-character prompt code. Switch to Table of Contents, paste that prompt code into the box and generate your table of contents. The TOC code is shown with the result.",target:"#promptTocBtn"},
  {title:"Switch between Prompt and TOC",text:"Use Switch to Table of Contents when you have your prompt code. Use Switch Back to Prompts whenever you need to return and create or review your prompt.",target:"#promptTocBtn"},
  {title:"Settings and Help",text:"Use Settings to manage your account and preferences. You can open this quick tour again from the sidebar whenever you need a reminder.",target:"#settingsNavBtn"}
];
let monkeyScoutTourIndex=0;
function closeMonkeyScoutTour(completed=false){
  const modal=document.getElementById("msTourBackdrop");if(modal)modal.classList.remove("show");
  document.querySelectorAll(".ms-tour-highlight").forEach(el=>el.classList.remove("ms-tour-highlight"));
  if(completed){try{localStorage.setItem("ms_first_visit_tour_complete","1");}catch(_){}}
}
function renderMonkeyScoutTourStep(){
  const step=MONKEY_SCOUT_TOUR_STEPS[monkeyScoutTourIndex];if(!step)return;
  // Move the workspace behind the guide to the area being explained.
  if(monkeyScoutTourIndex<=1) setView(APP_VIEWS.DASHBOARD);
  else if(monkeyScoutTourIndex===2) setView(APP_VIEWS.CHAT);
  else if(monkeyScoutTourIndex===3 || monkeyScoutTourIndex===5) setView(APP_VIEWS.PROMPT);
  else if(monkeyScoutTourIndex===4) setView(APP_VIEWS.TOC);
  document.querySelectorAll(".ms-tour-highlight").forEach(el=>el.classList.remove("ms-tour-highlight"));
  const target=document.querySelector(step.target);if(target){target.classList.add("ms-tour-highlight");if(step.target==="#dashboardHome"||step.target==="#dashboardBtn"||step.target==="#newChatBtn"||step.target==="#promptTocBtn")target.scrollIntoView?.({block:"nearest",behavior:"smooth"});}
  document.getElementById("msTourStep").textContent=`STEP ${monkeyScoutTourIndex+1} OF ${MONKEY_SCOUT_TOUR_STEPS.length}`;
  document.getElementById("msTourTitle").textContent=step.title;
  document.getElementById("msTourText").textContent=step.text;
  document.getElementById("msTourProgress").style.width=`${((monkeyScoutTourIndex+1)/MONKEY_SCOUT_TOUR_STEPS.length)*100}%`;
  document.getElementById("msTourNext").textContent=monkeyScoutTourIndex===MONKEY_SCOUT_TOUR_STEPS.length-1?"Finish":"Next";
}
function startMonkeyScoutTour(){monkeyScoutTourIndex=0;renderMonkeyScoutTourStep();document.getElementById("msTourBackdrop")?.classList.add("show");}
function initMonkeyScoutTour(){
  document.getElementById("msTourNext")?.addEventListener("click",()=>{if(monkeyScoutTourIndex<MONKEY_SCOUT_TOUR_STEPS.length-1){monkeyScoutTourIndex++;renderMonkeyScoutTourStep();}else closeMonkeyScoutTour(true);});
  document.getElementById("msTourSkip")?.addEventListener("click",()=>closeMonkeyScoutTour(true));
  document.getElementById("msTourClose")?.addEventListener("click",()=>closeMonkeyScoutTour(true));
  const restart=document.getElementById("restartMsTourBtn");
  if(restart){restart.addEventListener("click",startMonkeyScoutTour);restart.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();startMonkeyScoutTour();}});}
  let seen=false;try{seen=localStorage.getItem("ms_first_visit_tour_complete")==="1";}catch(_){}
  if(!seen){setTimeout(startMonkeyScoutTour,700);}
}

document.addEventListener("DOMContentLoaded", async () => {
  ensureWorkflowDelegation();
  loadAppSettings();

  // Paint a previously verified profile immediately, before any network request.
  try {
    const earlyId = localStorage.getItem("user_id") || "";
    if (/^\d+$/.test(earlyId)) {
      const earlyProfile = JSON.parse(localStorage.getItem("ms_profile_cache_" + earlyId) || "null");
      if (earlyProfile && earlyProfile.name) {
        const earlyName = document.getElementById("profileName");
        const earlyAvatar = document.getElementById("profileAvatar");
        const earlyEmail = document.getElementById("profileEmail");
        if (earlyName) earlyName.textContent = earlyProfile.name;
        if (earlyAvatar) earlyAvatar.textContent = earlyProfile.name.charAt(0).toUpperCase();
        if (earlyEmail) earlyEmail.textContent = earlyProfile.email || "";
        const earlyDashName = document.getElementById("dashUsername");
        const earlyDashAvatar = document.getElementById("dashAvatar");
        const earlyDashEmail = document.getElementById("dashUserEmail");
        if (earlyDashName) earlyDashName.textContent = earlyProfile.name;
        if (earlyDashAvatar) earlyDashAvatar.textContent = earlyProfile.name.charAt(0).toUpperCase();
        if (earlyDashEmail) earlyDashEmail.textContent = earlyProfile.email || "—";
      }
    }
  } catch (_) {}

  let userId = localStorage.getItem("user_id") || "";
  const mode = localStorage.getItem("ms_mode") || "";
  const wantsGuest = new URLSearchParams(location.search).get("guest") === "1" || mode === "guest";

  // Never keep an admin-owner session as the normal app user
  // (admin OTP used to write localStorage.user_id — clear that for dashboard)
  if (mode === "admin_only") {
    localStorage.removeItem("user_id");
    userId = "";
  }

  if (wantsGuest || !userId || !/^\d+$/.test(userId)) {
    userId = await ensureGuestSession();
  } else {
    localStorage.setItem("ms_mode", "user");
  }

  const aiFab = document.getElementById("aiFab");
  const aiChatWindow = document.getElementById("aiChatWindow");
  const aiChatBody = document.getElementById("aiChatBody");
  const aiChatHeader = document.getElementById("aiChatHeader");
  const aiChatInput = document.getElementById("aiChatInput");
  const aiChatSendBtn = document.getElementById("aiChatSendBtn");
  const copyBtn = document.getElementById("copyLatestBtn");

  aiFab.onclick = () => aiChatWindow.classList.toggle("show");
  document.getElementById("aiCloseBtn").onclick = () => aiChatWindow.classList.remove("show");
  document.getElementById("aiMinimizeBtn").onclick = () => aiChatWindow.classList.remove("show");

  aiChatSendBtn.onclick = sendFloatingMessage;
  aiChatInput.onkeydown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendFloatingMessage();
    }
  };

  copyBtn.addEventListener("click", async () => {
    if (!latestResultText) return;
    const success = await copyTextToClipboard(latestResultText);
    copyBtn.textContent = success ? "Copied!" : "Failed";
    setTimeout(() => { copyBtn.textContent = "Copy"; }, 1500);
  });

  // Pointer-based assistant window dragging (mouse, stylus and touch).
  let panelDragging = false;
  let panelOffsetX = 0, panelOffsetY = 0;
  aiChatHeader.addEventListener("pointerdown", (e) => {
    if (e.target.closest("button")) return;
    panelDragging = true;
    const rect = aiChatWindow.getBoundingClientRect();
    panelOffsetX = e.clientX - rect.left;
    panelOffsetY = e.clientY - rect.top;
    aiChatHeader.setPointerCapture?.(e.pointerId);
    e.preventDefault();
  });
  aiChatHeader.addEventListener("pointermove", (e) => {
    if (!panelDragging) return;
    const maxLeft = Math.max(8, window.innerWidth - aiChatWindow.offsetWidth - 8);
    const maxTop = Math.max(8, window.innerHeight - aiChatWindow.offsetHeight - 8);
    const left = Math.min(maxLeft, Math.max(8, e.clientX - panelOffsetX));
    const top = Math.min(maxTop, Math.max(8, e.clientY - panelOffsetY));
    aiChatWindow.style.left = `${left}px`;
    aiChatWindow.style.top = `${top}px`;
    aiChatWindow.style.right = "auto";
    aiChatWindow.style.bottom = "auto";
  });
  const stopPanelDrag = () => { panelDragging = false; };
  aiChatHeader.addEventListener("pointerup", stopPanelDrag);
  aiChatHeader.addEventListener("pointercancel", stopPanelDrag);

  // Drag the floating assistant button with touch or mouse. A short tap still opens it.
  let fabPointer = null;
  let fabMoved = false;
  let suppressFabClick = false;
  const fabSavedPosition = (() => {
    try { return JSON.parse(localStorage.getItem("monkeyScoutFabPosition") || "null"); }
    catch (_) { return null; }
  })();
  if (fabSavedPosition && Number.isFinite(fabSavedPosition.left) && Number.isFinite(fabSavedPosition.top)) {
    const left = Math.min(window.innerWidth - aiFab.offsetWidth - 8, Math.max(8, fabSavedPosition.left));
    const top = Math.min(window.innerHeight - aiFab.offsetHeight - 8, Math.max(8, fabSavedPosition.top));
    aiFab.style.left = `${left}px`; aiFab.style.top = `${top}px`;
    aiFab.style.right = "auto"; aiFab.style.bottom = "auto";
  }
  aiFab.addEventListener("pointerdown", (e) => {
    if (e.button !== undefined && e.button !== 0) return;
    const rect = aiFab.getBoundingClientRect();
    fabPointer = { id: e.pointerId, startX: e.clientX, startY: e.clientY, left: rect.left, top: rect.top };
    fabMoved = false;
    aiFab.setPointerCapture?.(e.pointerId);
  });
  aiFab.addEventListener("pointermove", (e) => {
    if (!fabPointer || fabPointer.id !== e.pointerId) return;
    const dx = e.clientX - fabPointer.startX;
    const dy = e.clientY - fabPointer.startY;
    if (!fabMoved && Math.hypot(dx, dy) < 7) return;
    fabMoved = true;
    e.preventDefault();
    const left = Math.min(window.innerWidth - aiFab.offsetWidth - 8, Math.max(8, fabPointer.left + dx));
    const top = Math.min(window.innerHeight - aiFab.offsetHeight - 8, Math.max(8, fabPointer.top + dy));
    aiFab.style.left = `${left}px`; aiFab.style.top = `${top}px`;
    aiFab.style.right = "auto"; aiFab.style.bottom = "auto";
  });
  const finishFabPointer = (e) => {
    if (!fabPointer || (e && fabPointer.id !== e.pointerId)) return;
    if (fabMoved) {
      suppressFabClick = true;
      const rect = aiFab.getBoundingClientRect();
      try { localStorage.setItem("monkeyScoutFabPosition", JSON.stringify({left: rect.left, top: rect.top})); } catch (_) {}
      setTimeout(() => { suppressFabClick = false; }, 350);
    }
    fabPointer = null;
  };
  aiFab.addEventListener("pointerup", finishFabPointer);
  aiFab.addEventListener("pointercancel", finishFabPointer);
  aiFab.addEventListener("click", (e) => {
    if (!suppressFabClick) return;
    e.preventDefault(); e.stopImmediatePropagation();
    suppressFabClick = false;
  }, true);

  if (userId && /^\d+$/.test(String(userId))) {
    // Instant paint from last successful profile so the sidebar does not flash "Guest".
    try {
      const cached = JSON.parse(localStorage.getItem("ms_profile_cache_" + userId) || "null");
      if (cached && cached.name) {
        document.getElementById("profileAvatar").innerText = cached.name.charAt(0).toUpperCase();
        document.getElementById("profileName").innerText = cached.name;
        document.getElementById("profileEmail").innerText = cached.email || "";
      } else if (isGuestMode()) {
        document.getElementById("profileAvatar").innerText = "G";
        document.getElementById("profileName").innerText = "Guest";
        document.getElementById("profileEmail").innerText = "Guest session · 4h on this device";
      } else {
        document.getElementById("profileName").innerText = "Loading profile…";
        document.getElementById("profileEmail").innerText = " ";
      }
    } catch (_) {}
    loadProfile(userId).then(() => applyGuestChrome()).catch(() => applyGuestChrome());
  } else {
    document.getElementById("profileAvatar").innerText = "G";
    document.getElementById("profileName").innerText = "Guest";
    document.getElementById("profileEmail").innerText = "Guest session · 4h on this device";
    applyGuestChrome();
  }
  loadChats();
  applyGuestChrome();

  document.getElementById("sendBtn").onclick = generatePaper;
  document.getElementById("micBtn").onclick = toggleRecording;
  document.getElementById("promptInput").oninput = autoResizeTextarea;
  document.getElementById("promptInput").onkeydown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      generatePaper();
    }
  };

  document.getElementById("navToggle").onclick = toggleSidebar;
  document.getElementById("overlay").onclick = toggleSidebar;
  document.getElementById("dotsBtn").onclick = (e) => {
    e.stopPropagation();
    document.getElementById("dotsMenu").classList.toggle("show");
  };
  document.getElementById("historyToggle").onclick = toggleHistory;
  document.getElementById("newChatBtn").onclick = startNewChat;
  document.getElementById("menuNewChat").onclick = () => { startNewChat(); closeDots(); };
  document.getElementById("promptTocBtn").onclick = () => {
    setView(APP_VIEWS.PROMPT);
    closeDots();
  };
  const dashBtn = document.getElementById("dashboardBtn");
  if (dashBtn) dashBtn.onclick = () => setView(APP_VIEWS.DASHBOARD);

  // Dashboard quick actions
  document.getElementById("dashNewProject")?.addEventListener("click", () => startNewChat());
  document.getElementById("dashPromptToc")?.addEventListener("click", () => setView(APP_VIEWS.PROMPT));
  document.getElementById("dashRecent")?.addEventListener("click", () => {
    const hist = document.getElementById("historyToggle");
    if (hist) hist.click();
  });

  document.addEventListener("click", (e) => {
    if (!e.target.closest(".top-actions")) closeDots();
  });

  repositionChatWindowAboveInput();
  autoResizeTextarea();
  // Land on Dashboard after login, then show the first-visit walkthrough.
  setView(APP_VIEWS.DASHBOARD);
  initMonkeyScoutTour();
});

function getWorkflowUserId(){const id=localStorage.getItem("user_id")||"";return /^\d+$/.test(String(id))?String(id):"";}

function setView(view) {
  appState.view = view;
  updateSidebarHighlight();

  const aiFab = document.getElementById("aiFab");
  const aiChatWindow = document.getElementById("aiChatWindow");
  if (aiFab) {
    aiFab.style.display = (view === APP_VIEWS.CHAT) ? "" : "none";
  }
  if (aiChatWindow) aiChatWindow.classList.remove("show");

  const inputContainer = document.querySelector(".input-container");
  const inputHint = document.querySelector(".input-hint");
  const chatArea = document.getElementById("chatArea");
  const dashHome = document.getElementById("dashboardHome");
  const topHeading = document.querySelector(".topbar .heading");

  const onDashboard = view === APP_VIEWS.DASHBOARD;
  const hideComposer = onDashboard || view === APP_VIEWS.PROMPT || view === APP_VIEWS.TOC;
  const chatActions = document.getElementById("chatActions");

  if (inputContainer) inputContainer.style.display = hideComposer ? "none" : "";
  if (inputHint) inputHint.style.display = hideComposer ? "none" : "";
  if (dashHome) dashHome.style.display = onDashboard ? "block" : "none";
  if (chatArea) chatArea.style.display = onDashboard ? "none" : "";
  if (chatActions && onDashboard) chatActions.style.display = "none";
  if (topHeading) {
    topHeading.textContent = onDashboard ? "Dashboard" :
      (view === APP_VIEWS.PROMPT || view === APP_VIEWS.TOC) ? "Prompt / TOC" : "Academic Editor";
  }

  if (view === APP_VIEWS.DASHBOARD) {
    refreshDashboardHome();
  } else if (view === APP_VIEWS.PROMPT) {
    renderPromptBuilderView();
  } else if (view === APP_VIEWS.TOC) {
    renderTOCView();
  } else if (view === APP_VIEWS.CHAT) {
    // Keep existing content when returning to chat unless empty
    if (chatArea && !chatArea.querySelector(".chat-msg") && !chatArea.querySelector(".document-container")) {
      renderDefaultChatView();
    }
  }
}

function updateSidebarHighlight() {
  const promptBtn = document.getElementById("promptTocBtn");
  const newChatBtn = document.getElementById("newChatBtn");
  const dashBtn = document.getElementById("dashboardBtn");
  const promptActive = appState.view === APP_VIEWS.PROMPT || appState.view === APP_VIEWS.TOC;

  if (newChatBtn) newChatBtn.classList.toggle("active", appState.view === APP_VIEWS.CHAT);
  if (dashBtn) dashBtn.classList.toggle("active", appState.view === APP_VIEWS.DASHBOARD);
  if (promptBtn) promptBtn.classList.toggle("active", promptActive);
}

function getTimeBasedGreeting() {
  // Use the viewer's local clock
  const hour = new Date().getHours();
  if (hour >= 5 && hour < 12) {
    return { title: "Good morning", line: "Good morning — how was your night?" };
  }
  if (hour >= 12 && hour < 17) {
    return { title: "Good afternoon", line: "Good afternoon — what do we have for today?" };
  }
  if (hour >= 17 && hour < 21) {
    return { title: "Good evening", line: "Good evening — hope you are having a great day." };
  }
  return { title: "Good night", line: "Good night — hope you had a good day." };
}

function escapeDashHtml(s) {
  return String(s || "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}

function refreshDashboardHome() {
  const greet = getTimeBasedGreeting();
  const nameEl = document.getElementById("dashUsername");
  const emailEl = document.getElementById("dashUserEmail");
  const greetEl = document.getElementById("dashGreetingLine");
  const avatarEl = document.getElementById("dashAvatar");
  const profileName = document.getElementById("profileName");
  const profileEmail = document.getElementById("profileEmail");

  const username = (currentUser && currentUser.username)
    || (profileName && profileName.textContent && profileName.textContent !== "Guest User" ? profileName.textContent.trim() : null)
    || "User";
  const email = (currentUser && currentUser.email)
    || (profileEmail && profileEmail.textContent ? profileEmail.textContent.trim() : "")
    || "—";

  if (nameEl) nameEl.textContent = username;
  if (emailEl) emailEl.textContent = email;
  if (greetEl) greetEl.textContent = greet.line;
  if (avatarEl) avatarEl.textContent = String(username).charAt(0).toUpperCase() || "U";

  const bal = document.getElementById("dashCreditBalance");
  if (bal) bal.textContent = "∞";

  // Load library (papers + images) from backend; fall back to local history
  const uid = localStorage.getItem("user_id") || "";
  const docsEl = document.getElementById("dashDocumentsList");
  const imgsEl = document.getElementById("dashImagesList");
  const actEl = document.getElementById("dashRecentActivity");
  const projEl = document.getElementById("dashStatProjects");
  const docsStat = document.getElementById("dashStatDocs");
  const imgStat = document.getElementById("dashStatImages");

  if (!uid || !/^\d+$/.test(uid)) {
    if (docsEl) docsEl.textContent = "Sign in to see your downloadable documents.";
    if (imgsEl) imgsEl.textContent = "Sign in to build an image library you can reuse in papers.";
    if (actEl) actEl.textContent = "Sign in to track recent activity.";
    if (projEl) projEl.textContent = "0";
    if (docsStat) docsStat.textContent = "0";
    if (imgStat) imgStat.textContent = "0";
    return;
  }

  fetch(`${API_URL}/user-library?user_id=${encodeURIComponent(uid)}`)
    .then(r => r.json().catch(() => ({})))
    .then(data => {
      const papers = Array.isArray(data.papers) ? data.papers : [];
      const images = Array.isArray(data.images) ? data.images : [];
      if (projEl) projEl.textContent = String(data.paper_count != null ? data.paper_count : papers.length);
      if (docsStat) docsStat.textContent = String(papers.filter(p => p.has_document).length);
      if (imgStat) imgStat.textContent = String(data.image_count != null ? data.image_count : images.length);

      if (docsEl) {
        if (!papers.length) {
          docsEl.innerHTML = "<span style='color:var(--muted)'>No papers yet. Create a project, merge it, then re-download Word/PDF from here anytime.</span>";
        } else {
          docsEl.innerHTML = papers.slice(0, 12).map(p => {
            const title = escapeDashHtml(p.title || "Untitled paper");
            const when = p.updated_at ? p.updated_at.slice(0, 10) : "";
            const ready = p.has_document;
            return `<div style="display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid var(--border);">
              <div style="min-width:0;flex:1;">
                <div style="font-weight:650;color:var(--text);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${title}</div>
                <div style="font-size:11px;color:var(--muted);margin-top:2px;">${when}${ready ? " · Document ready" : " · In progress"} · ${p.section_count || 0} sections</div>
              </div>
              <div style="display:flex;gap:6px;flex-shrink:0;">
                ${ready ? `<button type="button" data-open-project="${p.project_id}" style="border:1px solid var(--border);border-radius:8px;padding:6px 10px;font-size:11px;font-weight:700;background:var(--card);color:var(--text);cursor:pointer;">Open / export</button>` : `<button type="button" data-open-project="${p.project_id}" style="border:1px solid var(--border);border-radius:8px;padding:6px 10px;font-size:11px;font-weight:700;background:var(--card);color:var(--text);cursor:pointer;">Continue</button>`}
              </div>
            </div>`;
          }).join("");
          docsEl.querySelectorAll("[data-open-project]").forEach(btn => {
            btn.addEventListener("click", () => {
              // Jump to Recent Papers so the user can open the saved project and export again
              const hist = document.getElementById("historyToggle");
              if (hist) hist.click();
              const row = document.querySelector(`.submenu-item.recent-row[data-project-id="${btn.dataset.openProject}"], .submenu-item[data-project-id="${btn.dataset.openProject}"]`);
              if (row) row.click();
              else alert("Open Recent Papers and select this project to export Word or PDF again.");
            });
          });
        }
      }

      if (imgsEl) {
        // Merge server images with any locally cached uploads
        let localImgs = [];
        try { localImgs = JSON.parse(localStorage.getItem("ms_image_library_" + uid) || "[]"); } catch (_) {}
        const seen = new Set();
        const merged = [];
        [...images, ...localImgs].forEach(img => {
          const u = img.url || img.display_url;
          if (!u || seen.has(u)) return;
          seen.add(u);
          merged.push(img);
        });
        if (!merged.length) {
          imgsEl.innerHTML = "<span style='color:var(--muted)'>No images yet. When you add figures to a paper, they are saved here so you can reuse or download them later.</span>";
        } else {
          imgsEl.innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:8px;">` +
            merged.slice(0, 24).map(img => {
              const src = escapeDashHtml(img.display_url || img.url);
              const name = escapeDashHtml(img.filename || "Image");
              return `<div style="border:1px solid var(--border);border-radius:10px;overflow:hidden;background:#0b1220;">
                <a href="${src}" target="_blank" rel="noopener" title="${name}" style="display:block;">
                  <img src="${src}" alt="${name}" style="width:100%;height:72px;object-fit:cover;display:block;" loading="lazy"/>
                </a>
                <a href="${src}" download style="display:block;text-align:center;font-size:10px;font-weight:700;padding:5px 4px;color:var(--text);text-decoration:none;border-top:1px solid var(--border);">Download</a>
              </div>`;
            }).join("") + `</div>
            <p style="margin:10px 0 0;font-size:11px;color:var(--muted);">Tip: when adding an image in a chapter, choose <strong>Previous images</strong> to reuse these without re-uploading.</p>`;
        }
      }

      if (actEl) {
        if (!papers.length) {
          actEl.textContent = "No recent activity yet. Start a new project to begin.";
        } else {
          actEl.innerHTML = papers.slice(0, 8).map(p => {
            const title = escapeDashHtml(p.title || "Untitled paper");
            const when = p.updated_at ? p.updated_at.replace("T", " ").slice(0, 16) : "";
            const status = p.merged ? "Merged document" : `Section ${p.section_count || 0}`;
            return `<div style="padding:8px 0;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;gap:10px;">
              <span style="color:var(--text);font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${title}</span>
              <span style="color:var(--muted);font-size:12px;flex-shrink:0;">${status}${when ? " · " + when : ""}</span>
            </div>`;
          }).join("");
        }
      }
    })
    .catch(() => {
      if (docsEl) docsEl.textContent = "Could not load documents right now.";
      if (imgsEl) imgsEl.textContent = "Could not load images right now.";
      if (actEl) actEl.textContent = "Could not load activity.";
    });
}

function renderDefaultChatView() {
  const chatArea = document.getElementById("chatArea");
  chatArea.innerHTML = `
    <div class="welcome-placeholder" id="welcomeMsg">
      <h2>Monkey Scout Paper Generator</h2>
      Enter your topic or prompt below to research, structure, and generate a fully-formatted paper.
    </div>`;
  document.getElementById("promptInput").value = "";
  latestResultText = "";
  toggleCopyButton("");
  autoResizeTextarea();
}

function setFloatingAssistantVisibility() {
  const aiFab = document.getElementById("aiFab");
  if (aiFab) {
    aiFab.style.display = (appState.view === APP_VIEWS.CHAT) ? "" : "none";
  }
  const aiChatWindow = document.getElementById("aiChatWindow");
  if (aiChatWindow) aiChatWindow.classList.remove("show");
}

function repositionChatWindowAboveInput() {
  const aiWindow = document.getElementById('aiChatWindow');
  const input = document.getElementById('promptInput');
  if (!aiWindow || !input) return;

  const defaultBottom = 120;

  const doReposition = () => {
    try {
      const rect = input.getBoundingClientRect();
      const desiredBottom = Math.max(defaultBottom, Math.round(window.innerHeight - rect.top + 10));
      aiWindow.style.bottom = desiredBottom + 'px';
    } catch (e) {
      aiWindow.style.bottom = defaultBottom + 'px';
    }
  };

  input.addEventListener('focus', doReposition);
  input.addEventListener('blur', () => {
    setTimeout(() => {
      aiWindow.style.bottom = defaultBottom + 'px';
    }, 220);
  });

  window.addEventListener('resize', () => {
    clearTimeout(window._repositionTimeout);
    window._repositionTimeout = setTimeout(() => {
      if (document.activeElement === input) doReposition();
      else aiWindow.style.bottom = defaultBottom + 'px';
    }, 120);
  });

  document.getElementById('aiFab').addEventListener('click', () => {
    setTimeout(() => {
      if (document.activeElement === input) doReposition();
      else if (window.innerWidth > 600 && !aiWindow.style.top) aiWindow.style.bottom = defaultBottom + 'px';
    }, 80);
  });
}

function toggleRecording() {
  const btn = document.getElementById("micBtn");
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) { alert("Voice recognition not supported."); return; }
  if (isRecording) {
    if (recognition) recognition.stop();
    isRecording = false;
    btn.classList.remove("recording");
    return;
  }
  try {
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = "en-US";
    recognition.onstart = () => { isRecording = true; btn.classList.add("recording"); };
    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      const input = document.getElementById("promptInput");
      input.value += (input.value ? " " : "") + transcript;
      autoResizeTextarea();
    };
    recognition.onerror = (e) => { alert("Voice error: " + e.error); isRecording = false; btn.classList.remove("recording"); };
    recognition.onend = () => { isRecording = false; btn.classList.remove("recording"); };
    recognition.start();
  } catch (err) {
    alert("Microphone issue: " + err.message);
    isRecording = false;
    btn.classList.remove("recording");
  }
}

function closeDots() { document.getElementById("dotsMenu").classList.remove("show"); }

function toggleSidebar() {
  const sidebar = document.getElementById("sidebar");
  const overlay = document.getElementById("overlay");
  sidebar.classList.toggle("open");
  overlay.classList.toggle("show");
}

function loadAppSettings() {
  const saved = localStorage.getItem("app_settings");
  if (saved) appSettings = JSON.parse(saved);
  applyTheme();
}

function applyTheme() {
  if (appSettings.theme === "system") {
    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    document.documentElement.setAttribute("data-theme", prefersDark ? "dark" : "light");
  } else {
    document.documentElement.setAttribute("data-theme", appSettings.theme);
  }
}

async function loadProfile(userId) {
  try {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 6000);
    const res = await fetch(`${API_URL}/me?user_id=${userId}`, { signal: controller.signal });
    clearTimeout(timeoutId);
    if (res.status === 410) {
      // Guest expired — start a fresh local guest session
      localStorage.removeItem("user_id");
      localStorage.removeItem("ms_guest_user_id");
      await ensureGuestSession();
      document.getElementById("profileAvatar").innerText = "G";
      document.getElementById("profileName").innerText = "Guest";
      document.getElementById("profileEmail").innerText = "Previous guest session expired";
      applyGuestChrome();
      return false;
    }
    if (res.ok) {
      const data = await res.json();
      if (data.user) {
        currentUser = data.user;
        currentUser.id = currentUser.id || currentUser.user_id;
        if (currentUser.is_guest) localStorage.setItem("ms_mode", "guest");
        else localStorage.setItem("ms_mode", "user");
        const name = currentUser.is_guest ? "Guest" : (currentUser.username || (currentUser.email || "User").split("@")[0]);
        document.getElementById("profileAvatar").innerText = (name[0] || "G").toUpperCase();
        document.getElementById("profileName").innerText = name;
        document.getElementById("profileEmail").innerText = currentUser.is_guest
          ? "Guest session · 4h on this device"
          : (currentUser.email || "");
        try {
          localStorage.setItem("ms_profile_cache_" + userId, JSON.stringify({
            name: name,
            email: currentUser.is_guest ? "" : (currentUser.email || "")
          }));
        } catch (_) {}
        try { refreshDashboardHome(); } catch (_) {}
        return true;
      }
    }
  } catch (e) {
    console.warn("Backend offline or slow, using guest defaults.");
  }
  // If the profile API is unavailable, keep the last successful profile
  // instead of replacing the signed-in user's name with Guest User.
  try {
    const cached = JSON.parse(localStorage.getItem("ms_profile_cache_" + userId) || "null");
    if (cached && cached.name) {
      document.getElementById("profileAvatar").innerText = cached.name.charAt(0).toUpperCase();
      document.getElementById("profileName").innerText = cached.name;
      document.getElementById("profileEmail").innerText = cached.email || "";
      return true;
    }
  } catch (_) {}
  document.getElementById("profileAvatar").innerText = "G";
  document.getElementById("profileName").innerText = "Guest User";
  document.getElementById("profileEmail").innerText = "guest@monkeyscout.com";
  return true;
}

function autoResizeTextarea() {
  const textarea = document.getElementById("promptInput");
  if (!textarea) return;
  textarea.style.height = "auto";
  textarea.style.height = Math.min(textarea.scrollHeight, 160) + "px";
}

function startNewChat() {
  appState.view = APP_VIEWS.CHAT;
  setView(APP_VIEWS.CHAT);
  appState.promptBuilderDraft = null;
  appState.promptBuilderResult = null;
  appState.tocResult = null;
  appState.tocDraft = "";
  appState.tocLoading = false;

  document.getElementById("chatArea").innerHTML = `
    <div class="welcome-placeholder" id="welcomeMsg">
      <h2>Monkey Scout Paper Generator</h2>
      Enter your topic or prompt below to research, structure, and generate a fully-formatted paper.
    </div>`;
  document.getElementById("promptInput").value = "";
  latestResultText = "";
  toggleCopyButton("");
  activeChatHistory = [];
  activePaperProjectId = null; activeTocCode = null; activePromptCode = null; activePaperTitle = ""; tocGenerated = false; activeSectionOrder = 0; workflowArabicPage = 1;
  autoResizeTextarea();
}

function toggleCopyButton(text) {
  const chatActions = document.getElementById("chatActions");
  latestResultText = text || "";
  if (!latestResultText) {
    chatActions.style.display = "none";
    return;
  }
  chatActions.style.display = "flex";
  document.getElementById("copyLatestBtn").textContent = "Copy";
}

async function copyTextToClipboard(text) {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return true;
    }
    const temp = document.createElement("textarea");
    temp.value = text;
    temp.setAttribute("readonly", "");
    temp.style.position = "fixed";
    temp.style.top = "-9999px";
    document.body.appendChild(temp);
    temp.select();
    document.execCommand("copy");
    document.body.removeChild(temp);
    return true;
  } catch (err) {
    console.error("Copy failed:", err);
    return false;
  }
}

function copyLatestText() {
  return copyTextToClipboard(latestResultText);
}

function renderPromptBuilderView() {
  const chatArea = document.getElementById("chatArea");
  const draft = appState.promptBuilderDraft || defaultPromptBuilderDraft();
  const result = appState.promptBuilderResult;

  if (result && result.promptText) {
    chatArea.innerHTML = `
      <div class="prompt-toc-shell">
        <div class="prompt-toc-header">
          <div>
            <div class="prompt-toc-kicker">Prompt Builder</div>
            <h2>Generated Prompt</h2>
          </div>
          <button style="color: white;" class="prompt-toc-switch primary" id="switchToTocFromResultBtn" type="button">Switch to Table of Contents</button>
        </div>
        <div class="ai-message-board">
          <div class="ai-message">
            <div class="message-header">Generated prompt</div>
            <div class="message-body">${formatTextBlock(result.promptText)}</div>
            <div class="code-banner">
              Prompt code: <strong>${escapeHTML(result.promptCode || "N/A")}</strong>
            </div>
            <div class="message-actions">
              <button type="button" id="copyPromptTextBtn">Copy Prompt</button>
              <button type="button" id="copyPromptCodeBtn">Copy Code</button>
              <button type="button" id="editPromptBtn">Edit Prompt</button>
              <button type="button" id="switchToTocFromResultBtn2" class="primary">Switch to Table of Contents</button>
            </div>
          </div>
        </div>
      </div>
    `;

    document.getElementById("switchToTocFromResultBtn").addEventListener("click", () => setView(APP_VIEWS.TOC));
    document.getElementById("switchToTocFromResultBtn2").addEventListener("click", () => setView(APP_VIEWS.TOC));
    document.getElementById("copyPromptTextBtn").addEventListener("click", async () => {
      const ok = await copyTextToClipboard(result.promptText);
      if (ok) alert("Prompt text copied.");
    });
    document.getElementById("copyPromptCodeBtn").addEventListener("click", async () => {
      const ok = await copyTextToClipboard(result.promptCode || "");
      if (ok) alert("Prompt code copied.");
    });
    document.getElementById("editPromptBtn").addEventListener("click", () => {
      appState.promptBuilderResult = null;
      renderPromptBuilderView();
    });
    return;
  }

  chatArea.innerHTML = `
    <div class="prompt-toc-shell">
      <div class="prompt-toc-header">
        <div>
          <div class="prompt-toc-kicker">Prompt Builder</div>
          <h2>Build your term-paper prompt</h2>
        </div>
        <button style="color: white;" class="prompt-toc-switch primary" id="switchToTocBtn" type="button">Switch to Table of Contents</button>
      </div>
      <div class="prompt-builder-panel">
        <form id="promptBuilderPageForm" class="prompt-builder-form">
          <div class="form-field full">
            <label for="pbTopic">Term-paper topic *</label>
            <input id="pbTopic" name="pbTopic" required maxlength="300" value="${escapeHTML(draft.topic || "")}" placeholder="Enter the complete research topic">
          </div>
          <div class="form-field full academic-level-field">
            <label>Academic level *</label>
            <div class="academic-level-buttons" id="pbAcademicLevels" role="group" aria-label="Select academic level">
              ${[100,200,300,400,500,600,700].map(level => `<button type="button" class="academic-level-btn ${String(draft.academic_level || "100 Level") === `${level} Level` ? "active" : ""}" data-level="${level} Level" aria-pressed="${String(draft.academic_level || "100 Level") === `${level} Level` ? "true" : "false"}">${level} Level</button>`).join("")}
            </div>
            <small class="image-mode-help">Choose the student's current academic level. It controls the depth of explanations, technical detail, examples and sources throughout the paper.</small>
          </div>

          <div class="form-field">
            <label for="pbPages">Target A4 pages</label>
            <input id="pbPages" name="pbPages" type="number" min="1" max="500" value="${escapeHTML(draft.pages || 20)}">
          </div>

          <div class="form-field">
            <label for="pbChapters">Number of chapters (flexible: 1–12)</label>
            <input id="pbChapters" name="pbChapters" type="number" min="1" max="12" value="${escapeHTML(draft.chapters || 5)}">
          </div>

          <div class="form-field full image-mode-field">
            <label class="image-mode-label" for="pbImages">Illustrations in this paper</label>
            <div class="checkbox-row image-mode-row">
              <label><input type="checkbox" id="pbImages" name="pbImages" ${draft.include_images ? "checked" : ""}></label>
            </div>
            <small class="image-mode-help">Images and visual placeholders are never added unless you switch this on. If it stays off, every chapter is text-only, even when the topic could benefit from a diagram. When enabled, the AI may suggest only useful, clearly described placeholders; you add the actual images yourself. Lecturer instructions against visuals always take priority.</small>
          </div>

          <div class="form-field">
            <label for="pbBodySize">Body font size (pt)</label>
            <input id="pbBodySize" name="pbBodySize" type="number" min="8" max="24" value="${escapeHTML(draft.body_font_size || 12)}">
          </div>

          <div class="form-field">
            <label for="pbStructure">Academic structure</label>
            <select id="pbStructure" name="pbStructure">
              <option value="Flexible academic structure (1–12 chapters)" ${draft.structure === "Flexible academic structure (1–12 chapters)" ? "selected" : ""}>Flexible academic structure (1–12 chapters)</option>
              <option value="Standard academic structure" ${draft.structure === "Standard academic structure" ? "selected" : ""}>Standard academic structure</option>
              <option value="Five-chapter research project" ${draft.structure === "Five-chapter research project" ? "selected" : ""}>Five-chapter research project</option>
              <option value="Essay with introduction, body and conclusion" ${draft.structure === "Essay with introduction, body and conclusion" ? "selected" : ""}>Essay: introduction, body and conclusion</option>
              <option value="Use the institution's specified structure" ${draft.structure === "Use the institution's specified structure" ? "selected" : ""}>Institution-specific structure</option>
              <option value="Custom structure supplied in instructions" ${draft.structure === "Custom structure supplied in instructions" ? "selected" : ""}>Custom structure</option>
            </select>
          </div>

          <div class="form-field">
            <label for="pbInstitution">Institution / University</label>
            <input id="pbInstitution" name="pbInstitution" value="${escapeHTML(draft.institution || "")}" placeholder="Leave blank if not provided">
          </div>

          <div class="form-field">
            <label for="pbFaculty">Faculty</label>
            <input id="pbFaculty" name="pbFaculty" value="${escapeHTML(draft.faculty || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbDepartment">Department</label>
            <input id="pbDepartment" name="pbDepartment" value="${escapeHTML(draft.department || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbCourseTitle">Course title</label>
            <input id="pbCourseTitle" name="pbCourseTitle" value="${escapeHTML(draft.course_title || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbCourseCode">Course code</label>
            <input id="pbCourseCode" name="pbCourseCode" value="${escapeHTML(draft.course_code || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbStudentName">Student name</label>
            <input id="pbStudentName" name="pbStudentName" value="${escapeHTML(draft.student_name || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbRegNo">Registration / matric number</label>
            <input id="pbRegNo" name="pbRegNo" value="${escapeHTML(draft.registration_number || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbLecturer">Lecturer / supervisor</label>
            <input id="pbLecturer" name="pbLecturer" value="${escapeHTML(draft.lecturer_name || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbSession">Academic session</label>
            <input id="pbSession" name="pbSession" value="${escapeHTML(draft.academic_session || "")}" placeholder="e.g. 2026/2027">
          </div>

          <div class="form-field">
            <label for="pbSubmissionDate">Submission date</label>
            <input id="pbSubmissionDate" name="pbSubmissionDate" value="${escapeHTML(draft.submission_date || "")}" placeholder="Optional">
          </div>

          <div class="form-field">
            <label for="pbH1">Heading 1 size (pt)</label>
            <input id="pbH1" name="pbH1" type="number" min="8" max="36" value="${escapeHTML(draft.heading1_size || 14)}">
          </div>

          <div class="form-field">
            <label for="pbH2">Heading 2 size (pt)</label>
            <input id="pbH2" name="pbH2" type="number" min="8" max="32" value="${escapeHTML(draft.heading2_size || 14)}">
          </div>

          <div class="form-field">
            <label for="pbH3">Heading 3 size (pt)</label>
            <input id="pbH3" name="pbH3" type="number" min="8" max="28" value="${escapeHTML(draft.heading3_size || 12)}">
          </div>

          <div class="form-field full">
            <label>Heading emphasis</label>
            <div class="checkbox-row">
              <label><input type="checkbox" id="pbH1Bold" name="pbH1Bold" ${draft.heading1_bold === false ? "" : "checked"}> Heading 1 bold</label>
              <label><input type="checkbox" id="pbH2Bold" name="pbH2Bold" ${draft.heading2_bold === false ? "" : "checked"}> Heading 2 bold</label>
              <label><input type="checkbox" id="pbH3Bold" name="pbH3Bold" ${draft.heading3_bold === false ? "" : "checked"}> Heading 3 bold</label>
            </div>
          </div>

          <div class="form-field full">
            <label for="pbInstructions">Other academic requirements</label>
            <textarea id="pbInstructions" name="pbInstructions" placeholder="Citation style, institution guidelines, required preliminary pages, margins, line spacing, methodology, sources, and other instructions...">${escapeHTML(draft.instructions || "")}</textarea>
          </div>

          <div class="form-field full">
            <div class="form-actions">
              <button class="primary-btn" id="pbSaveBtn" type="submit">Save Prompt & Generate Code</button>
              <button class="secondary-btn" id="pbResetBtn" type="button">Reset</button>
            </div>
            <div class="status-box" id="pbStatus" aria-live="polite"></div>
          </div>
        </form>
      </div>
    </div>
  `;

  document.getElementById("switchToTocBtn").addEventListener("click", () => setView(APP_VIEWS.TOC));
  document.getElementById("pbResetBtn").addEventListener("click", () => {
    appState.promptBuilderDraft = defaultPromptBuilderDraft();
    renderPromptBuilderView();
  });
  document.getElementById("promptBuilderPageForm").addEventListener("submit", handlePromptBuilderSubmit);
  document.querySelectorAll("#pbAcademicLevels .academic-level-btn").forEach(button => {
    button.addEventListener("click", () => {
      document.querySelectorAll("#pbAcademicLevels .academic-level-btn").forEach(item => {
        const selected = item === button;
        item.classList.toggle("active", selected);
        item.setAttribute("aria-pressed", selected ? "true" : "false");
      });
      if (appState.promptBuilderDraft) appState.promptBuilderDraft.academic_level = button.dataset.level;
    });
  });
}

function defaultPromptBuilderDraft() {
  return {
    topic: "",
    academic_level: "100 Level",
    pages: 20,
    chapters: 5,
    conclusion_mode: "separate",
    include_images: false,
    body_font_size: 12,
    heading1_size: 14,
    heading2_size: 14,
    heading3_size: 12,
    heading1_bold: true,
    heading2_bold: true,
    heading3_bold: true,
    structure: "Flexible academic structure (1–12 chapters)",
    instructions: "",
    institution: "",
    faculty: "",
    department: "",
    course_title: "",
    course_code: "",
    student_name: "",
    registration_number: "",
    lecturer_name: "",
    academic_session: "",
    submission_date: ""
  };
}

function getFormDraftFromInputs() {
  return {
    topic: document.getElementById("pbTopic") ? document.getElementById("pbTopic").value.trim() : "",
    academic_level: document.querySelector("#pbAcademicLevels .academic-level-btn.active")?.dataset.level || "100 Level",
    pages: document.getElementById("pbPages") ? document.getElementById("pbPages").value : 20,
    chapters: document.getElementById("pbChapters") ? document.getElementById("pbChapters").value : 5,
    include_images: document.getElementById("pbImages") ? document.getElementById("pbImages").checked : false,
    body_font_size: document.getElementById("pbBodySize") ? document.getElementById("pbBodySize").value : 12,
    heading1_size: document.getElementById("pbH1") ? document.getElementById("pbH1").value : 14,
    heading2_size: document.getElementById("pbH2") ? document.getElementById("pbH2").value : 14,
    heading3_size: document.getElementById("pbH3") ? document.getElementById("pbH3").value : 12,
    heading1_bold: document.getElementById("pbH1Bold") ? document.getElementById("pbH1Bold").checked : true,
    heading2_bold: document.getElementById("pbH2Bold") ? document.getElementById("pbH2Bold").checked : true,
    heading3_bold: document.getElementById("pbH3Bold") ? document.getElementById("pbH3Bold").checked : true,
    structure: document.getElementById("pbStructure") ? document.getElementById("pbStructure").value : "Flexible academic structure (1–12 chapters)",
    instructions: document.getElementById("pbInstructions") ? document.getElementById("pbInstructions").value.trim() : "",
    institution: document.getElementById("pbInstitution") ? document.getElementById("pbInstitution").value.trim() : "",
    faculty: document.getElementById("pbFaculty") ? document.getElementById("pbFaculty").value.trim() : "",
    department: document.getElementById("pbDepartment") ? document.getElementById("pbDepartment").value.trim() : "",
    course_title: document.getElementById("pbCourseTitle") ? document.getElementById("pbCourseTitle").value.trim() : "",
    course_code: document.getElementById("pbCourseCode") ? document.getElementById("pbCourseCode").value.trim() : "",
    student_name: document.getElementById("pbStudentName") ? document.getElementById("pbStudentName").value.trim() : "",
    registration_number: document.getElementById("pbRegNo") ? document.getElementById("pbRegNo").value.trim() : "",
    lecturer_name: document.getElementById("pbLecturer") ? document.getElementById("pbLecturer").value.trim() : "",
    academic_session: document.getElementById("pbSession") ? document.getElementById("pbSession").value.trim() : "",
    submission_date: document.getElementById("pbSubmissionDate") ? document.getElementById("pbSubmissionDate").value.trim() : ""
  };
}

async function handlePromptBuilderSubmit(event) {
  event.preventDefault();

  const form = document.getElementById("promptBuilderPageForm");
  if (!form) return;

  const draft = getFormDraftFromInputs();
  appState.promptBuilderDraft = draft;

  if (!draft.topic || !draft.topic.trim()) {
    const status = document.getElementById("pbStatus");
    status.textContent = "Please fill in the required Term-paper topic field.";
    status.className = "status-box error";
    return;
  }

  const userId = getWorkflowUserId();
  if (!userId) {
    const status = document.getElementById("pbStatus");
    status.textContent = "Please sign in to save this prompt and generate its code.";
    status.className = "status-box error";
    return;
  }

  const status = document.getElementById("pbStatus");
  const submitBtn = document.getElementById("pbSaveBtn");
  status.textContent = "Analysing your topic, organising the discussion points, and preparing the master plan before generating your prompt code...";
  status.className = "status-box";
  submitBtn.disabled = true;

  try {
    const config = {
      topic: draft.topic,
      academic_level: draft.academic_level || "100 Level",
      pages: draft.pages,
      chapters: draft.chapters,
      include_images: !!draft.include_images,
      conclusion_mode: "separate",
      body_font_size: draft.body_font_size,
      heading1_size: draft.heading1_size,
      heading2_size: draft.heading2_size,
      heading3_size: draft.heading3_size,
      heading1_bold: draft.heading1_bold,
      heading2_bold: draft.heading2_bold,
      heading3_bold: draft.heading3_bold,
      structure: draft.structure,
      instructions: draft.instructions,
      institution: draft.institution,
      faculty: draft.faculty,
      department: draft.department,
      course_title: draft.course_title,
      course_code: draft.course_code,
      student_name: draft.student_name,
      registration_number: draft.registration_number,
      lecturer_name: draft.lecturer_name,
      academic_session: draft.academic_session,
      submission_date: draft.submission_date
    };

    const res = await fetch(`${API_URL}/prompt-builder`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: userId, config })
    });

    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.error || "Topic planning and prompt generation failed.");
    }

    const extracted = extractPromptResult(data);

    if (!extracted.promptText || !/^[A-Z0-9]{5}$/.test(extracted.promptCode)) {
      throw new Error("The backend did not return a complete prompt and prompt code.");
    }

    appState.promptBuilderResult = { ...extracted, academicPlan: data.academic_plan || "" };
    activePromptCode = extracted.promptCode;
    latestResultText = extracted.promptText;
    toggleCopyButton(extracted.promptText);

    if (navigator.clipboard && window.isSecureContext) {
      try {
        await copyTextToClipboard(extracted.promptCode);
      } catch (err) {
        console.warn("Clipboard permission denied for prompt code.");
      }
    }

    renderPromptBuilderView();

    status.textContent = "";
  } catch (err) {
    status.textContent = err.message || "Unable to save the prompt right now.";
    status.className = "status-box error";
  } finally {
    submitBtn.disabled = false;
  }
}

function extractPromptResult(data) {
  const promptText = firstAvailable(
    data.result,
    data.generated_prompt,
    data.prompt,
    data.text,
    data.output,
    data.prompt_text,
    data.generatedText,
    data.generated_prompt_text,
    data.generatedPrompt,
    data.generated_prompt_text
  );

  const promptCode = firstAvailable(
    data.prompt_code,
    data.promptCode,
    data.code,
    data.generated_code,
    data.generatedCode,
    data.prompt_id
  );

  return {
    promptText: String(promptText || "").trim(),
    promptCode: String(promptCode || "").trim().toUpperCase()
  };
}

function renderTOCView() {
  const chatArea = document.getElementById("chatArea");
  const currentCode = appState.tocDraft || "";

  chatArea.innerHTML = `
    <div class="prompt-toc-shell">
      <div class="prompt-toc-header">
        <div>
          <div class="prompt-toc-kicker">Table of Contents</div>
          <h2>Generate a Table of Contents</h2>
        </div>
        <button style="color: white;" class="prompt-toc-switch primary" id="switchBackToPromptBtn" type="button">Switch Back to Prompts</button>
      </div>

      <div class="prompt-toc-panel">
        <form id="tocForm" class="toc-form">
          <label class="toc-label" for="tocPromptCodeInput">Paste saved five-character prompt code</label>
          <input
            class="toc-input"
            id="tocPromptCodeInput"
            name="tocPromptCodeInput"
            maxlength="5"
            value="${escapeHTML(currentCode)}"
            placeholder="ABC12"
            autocomplete="off"
            spellcheck="false"
          />
          <div class="form-actions">
            <button class="primary-btn" id="generateTocBtn" type="submit">
              ${appState.tocLoading ? "Generating..." : "Generate Table of Contents"}
            </button>
            <button class="secondary-btn" id="clearTocBtn" type="button">Clear</button>
          </div>
          <div id="tocStatus" class="status-box" aria-live="polite"></div>
        </form>
      </div>

      ${renderTOCResultBoard()}
    </div>
  `;

  document.getElementById("switchBackToPromptBtn").addEventListener("click", () => setView(APP_VIEWS.PROMPT));
  document.getElementById("clearTocBtn").addEventListener("click", () => {
    appState.tocDraft = "";
    appState.tocResult = null;
    renderTOCView();
  });
  document.getElementById("tocForm").addEventListener("submit", handleTOCSubmit);
}

function renderTOCResultBoard() {
  if (!appState.tocResult || !appState.tocResult.tocText) {
    return "";
  }

  const { promptCode, tocCode, tocText } = appState.tocResult;

  return `
    <div class="ai-message-board">
      <div class="ai-message">
        <div class="message-header">Generated TOC</div>
        <div class="message-body">${formatTextBlock(tocText)}</div>
        <div class="code-banner">
          Prompt code: <strong>${escapeHTML(promptCode || "N/A")}</strong><br>
          TOC code: <strong>${escapeHTML(tocCode || "N/A")}</strong>
        </div>
        <div class="message-actions">
          <button type="button" id="copyTocTextBtn">Copy TOC</button>
          <button type="button" id="copyTocCodeBtn">Copy TOC Code</button>
          <button type="button" id="copyBothCodesBtn">Copy Both Codes</button>
          <button type="button" id="retryTOCBtn" class="primary">Generate Again</button>
        </div>
      </div>
    </div>
  `;
}

async function handleTOCSubmit(event) {
  event.preventDefault();

  const status = document.getElementById("tocStatus");
  const input = document.getElementById("tocPromptCodeInput");
  if (!input) return;

  const promptCode = input.value.trim().toUpperCase();
  appState.tocDraft = promptCode;

  if (!/^[A-Z0-9]{5}$/i.test(promptCode)) {
    status.textContent = "Please enter a valid five-character prompt code.";
    status.className = "status-box error";
    return;
  }

  const userId = getWorkflowUserId();
  if (!userId) {
    status.textContent = "Please sign in to generate a table of contents.";
    status.className = "status-box error";
    return;
  }

  status.textContent = "Generating table of contents...";
  status.className = "status-box";
  appState.tocLoading = true;
  renderTOCView();

  try {
    let tocPayload = { user_id: userId, prompt_code: promptCode };
    let res = await fetch(`${API_URL}/build-toc`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(tocPayload)
    });
    let data = await res.json();

    if (!res.ok) throw new Error(data.error || "Unable to generate the table of contents.");

    const extracted = extractTOCResult(data, promptCode);

    if (!extracted.tocText || !/^[A-Z0-9]{5}$/.test(extracted.tocCode) || extracted.promptCode !== promptCode) {
      throw new Error("The backend did not return a valid table of contents and TOC code.");
    }

    appState.tocResult = extracted;
    activePromptCode = extracted.promptCode || promptCode;
    activeTocCode = extracted.tocCode;
    appState.tocLoading = false;

    const combined = `PROMPT: ${extracted.promptCode} TOC: ${extracted.tocCode}`;
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await copyTextToClipboard(combined);
      } catch (err) {
        console.warn("Clipboard permission denied for TOC combined codes.");
      }
    }

    renderTOCView();

    const finalStatus = document.getElementById("tocStatus");
    if (finalStatus) {
      finalStatus.textContent = "Table of contents generated successfully.";
      finalStatus.className = "status-box success";
    }

    setTimeout(() => {
      const finalAction = document.getElementById("copyBothCodesBtn");
      if (finalAction) {
        finalAction.addEventListener("click", async () => {
          const ok = await copyTextToClipboard(combined);
          alert(ok ? "Combined codes copied." : "Unable to copy combined codes.");
        });
      }
    }, 0);

    const toctextBtn = document.getElementById("copyTocTextBtn");
    if (toctextBtn) {
      toctextBtn.addEventListener("click", async () => {
        const ok = await copyTextToClipboard(extracted.tocText);
        alert(ok ? "TOC text copied." : "Unable to copy TOC text.");
      });
    }

    const tocCodeBtn = document.getElementById("copyTocCodeBtn");
    if (tocCodeBtn) {
      tocCodeBtn.addEventListener("click", async () => {
        const ok = await copyTextToClipboard(extracted.tocCode);
        alert(ok ? "TOC code copied." : "Unable to copy TOC code.");
      });
    }

    const copyBothBtn = document.getElementById("copyBothCodesBtn");
    if (copyBothBtn) {
      copyBothBtn.addEventListener("click", async () => {
        const ok = await copyTextToClipboard(combined);
        alert(ok ? "Combined codes copied." : "Unable to copy combined codes.");
      });
    }

    const retryBtn = document.getElementById("retryTOCBtn");
    if (retryBtn) {
      retryBtn.addEventListener("click", () => {
        appState.tocResult = null;
        renderTOCView();
      });
    }
  } catch (err) {
    appState.tocLoading = false;
    renderTOCView();

    const errorStatus = document.getElementById("tocStatus");
    if (errorStatus) {
      errorStatus.textContent = err.message || "Unable to generate the table of contents right now.";
      errorStatus.className = "status-box error";
    }
  }
}

function extractTOCResult(data, fallbackPromptCode) {
  const tocText = firstAvailable(
    data.toc,
    data.result,
    data.table_of_contents,
    data.generated_toc,
    data.output,
    data.text,
    data.generatedTOC
  );

  const tocCode = firstAvailable(
    data.toc_code,
    data.tocCode,
    data.code,
    data.generated_code,
    data.generatedCode
  );

  return {
    promptCode: firstAvailable(data.prompt_code, data.promptCode, fallbackPromptCode, "").toUpperCase(),
    tocCode: String(tocCode || "").trim().toUpperCase(),
    tocText: String(tocText || "").trim()
  };
}

function getChatKey() {
  return "chats_" + (currentUser?.id || "guest");
}

function saveChatSession() {
  const first = activeChatHistory.find(item => item && item.prompt);
  if (!first) return;

  let chats = JSON.parse(localStorage.getItem(getChatKey()) || "[]");

  // Prefer the paper topic for workflow sessions (what the user sees in Recent)
  const topicTitle = (activePaperTitle || "").trim();
  const isWorkflow = !!(activePaperProjectId || activePromptCode);
  const displayTitle = (isWorkflow && topicTitle)
    ? topicTitle.substring(0, 80)
    : String(first.prompt || "Paper").substring(0, 50);

  // Stable id for term-code projects so resume updates the same Recent row
  const sessionId = (isWorkflow && activePromptCode && activeTocCode)
    ? `wf_${activePromptCode}_${activeTocCode}`
    : (first.id || Date.now());

  const sessionData = {
    id: sessionId,
    title: displayTitle,
    prompt_code: activePromptCode || null,
    toc_code: activeTocCode || null,
    project_id: activePaperProjectId || null,
    workflow: isWorkflow,
    messages: activeChatHistory,
    time: Date.now()
  };

  first.id = sessionData.id;

  const existingIdx = chats.findIndex(c => String(c.id) === String(sessionData.id));
  if (existingIdx !== -1) {
    chats[existingIdx] = sessionData;
  } else {
    chats.unshift(sessionData);
  }

  localStorage.setItem(getChatKey(), JSON.stringify(chats.slice(0, 20)));
  loadChats();
}

function loadChats() {
  const submenu = document.getElementById("historySubmenu");
  if (!submenu) return;

  // Local chat history (topic title for workflow rows)
  let chats = JSON.parse(localStorage.getItem(getChatKey()) || "[]");

  // Also pull server workflow projects so Recent shows the topic even on another device
  const uid = localStorage.getItem("user_id") || "";
  const render = (extraProjects) => {
    const byKey = new Map();
    (extraProjects || []).forEach(p => {
      const key = `wf_${p.prompt_code}_${p.toc_code}`;
      byKey.set(key, {
        id: key,
        title: p.title || "Untitled paper",
        prompt_code: p.prompt_code,
        toc_code: p.toc_code,
        project_id: p.project_id,
        workflow: true,
        merged: !!p.merged,
        time: p.updated_at ? Date.parse(p.updated_at) : 0
      });
    });
    chats.forEach(c => {
      const key = String(c.id);
      if (!byKey.has(key)) byKey.set(key, c);
      else {
        // Prefer local title if present, keep codes from either
        const existing = byKey.get(key);
        byKey.set(key, { ...existing, ...c, title: c.title || existing.title });
      }
    });
    const rows = [...byKey.values()].sort((a, b) => (b.time || 0) - (a.time || 0)).slice(0, 20);
    if (!rows.length) {
      submenu.innerHTML = `<div class="submenu-item" style="color:var(--muted)">No history yet</div>`;
      return;
    }
    submenu.innerHTML = rows.map((c, i) => {
      const label = escapeHTML((c.title || "Paper").substring(0, 40));
      const open = (c.workflow && c.prompt_code && c.toc_code)
        ? `openWorkflowFromRecent('${c.prompt_code}','${c.toc_code}')` : `openChatSession(${i})`;
      const pid = escapeHTML(String(c.project_id || c.id || ""));
      return `<div class="submenu-item recent-row" data-project-id="${pid}" data-prompt-code="${escapeHTML(String(c.prompt_code || ""))}" data-toc-code="${escapeHTML(String(c.toc_code || ""))}" title="${label}" style="display:flex;align-items:center;justify-content:space-between;gap:8px">
        <span style="flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;cursor:pointer" onclick="${open}">${label}</span>
        <button type="button" class="recent-delete-dots" aria-label="Recent item menu" onclick="event.stopPropagation();toggleRecentDeleteMenu(this)">⋮</button>
        <div class="recent-delete-menu" style="display:none;position:absolute;z-index:1000"><button onclick="event.stopPropagation();deleteRecentItem(${i})">Delete chat</button></div>
      </div>`;
    }).join("");
    // stash ordered list for non-workflow open by index
    window.__recentChatRows = rows;
  };

  render([]);
  if (uid && String(uid).match(/^\d+$/)) {
    fetch(`${API_URL}/workflow-projects?user_id=${encodeURIComponent(uid)}`)
      .then(r => r.json())
      .then(data => render(data.projects || []))
      .catch(() => render([]));
  }
}



function toggleRecentDeleteMenu(btn) {
  document.querySelectorAll(".recent-delete-menu").forEach(m => m.style.display = "none");
  const menu = btn.parentElement.querySelector(".recent-delete-menu");
  if (menu) menu.style.display = menu.style.display === "none" ? "block" : "none";
}
async function deleteRecentItem(index) {
  const rows = window.__recentChatRows || [];
  const item = rows[index]; if (!item) return;
  const uid = localStorage.getItem("user_id") || "";
  const pid = item.project_id || item.id;
  // Remove from visible/local state immediately.
  rows.splice(index,1); window.__recentChatRows = rows;
  const submenu = document.getElementById("historySubmenu");
  if (submenu) { const row = submenu.children[index]; if (row) row.remove(); }
  const removeFromArray = key => { try { const a=JSON.parse(localStorage.getItem(key)||"[]"); localStorage.setItem(key,JSON.stringify(a.filter(x=>String(x.id)!==String(item.id)&&String(x.project_id)!==String(pid)))); }catch(_){} };
  ["recent_chats","recent_papers","projects","monkey_scout_projects",getChatKey()].forEach(removeFromArray);
  ["project_"+pid,"chat_"+pid].forEach(k=>localStorage.removeItem(k));
  try {
    const payload={user_id:uid,project_id:pid,session_id:item.id,prompt_code:item.prompt_code,toc_code:item.toc_code};
    let r=await fetch(`${API_URL}/projects/${encodeURIComponent(pid)}`,{method:"DELETE",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
    if(!r.ok) r=await fetch(`${API_URL}/delete-project`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  } catch(e){console.warn("Server deletion pending",e);}
  loadChats();
}

async function openWorkflowFromRecent(promptCode, tocCode) {
  // Always leave Dashboard and open the Academic Editor immediately
  try { setView(APP_VIEWS.CHAT); } catch (_) {}
  try {
    const codes = { prompt_code: String(promptCode).toUpperCase(), toc_code: String(tocCode).toUpperCase() };
    await startPaperWithCodes(codes, `PROMPT: ${codes.prompt_code} TOC: ${codes.toc_code}`);
    try { await refreshListOfFigures(); } catch (_) {}
  } catch (err) {
    alert(err.message || "Could not open this paper.");
  }
  const submenu = document.getElementById("historySubmenu");
  if (submenu && submenu.classList.contains("show")) toggleHistory();
}

function openChatSession(index) {
  const rows = window.__recentChatRows || JSON.parse(localStorage.getItem(getChatKey()) || "[]");
  const session = rows[index];
  if (!session) return;

  // Workflow sessions always resume from the server so figures/size/position stay correct
  if (session.workflow && session.prompt_code && session.toc_code) {
    openWorkflowFromRecent(session.prompt_code, session.toc_code);
    return;
  }

  document.getElementById("chatArea").innerHTML = "";

  if (session.messages && session.messages.length) {
    activeChatHistory = session.messages;
    session.messages.forEach(m => {
      if (m.prompt) addMessage("user", m.prompt);
      if (m.isPaper && m.result) {
        const htmlContent = markdownToHTML(m.result);
        const wordCount = m.result.split(/\s+/).length;
        const pageCount = Math.max(1, Math.ceil(wordCount / 250));
        const paginatedHTML = createA4Pages(htmlContent, wordCount, pageCount);
        addMessage("paper", paginatedHTML);
        latestResultText = m.result;
        toggleCopyButton(m.result);
      }
    });
  }

  toggleHistory();
}

function toggleHistory() {
  const submenu = document.getElementById("historySubmenu");
  const arrow = document.getElementById("historyArrow");
  submenu.classList.toggle("show");
  arrow.style.transform = submenu.classList.contains("show") ? "rotate(90deg)" : "rotate(0deg)";
  // Always refresh from server when opening so Dashboard → Recent works immediately
  if (submenu.classList.contains("show")) {
    try { loadChats(); } catch (_) {}
  }
}

function logout() {
  localStorage.removeItem("user_id");
  window.location.href = "index.html";
}

async function generatePaper() {
  if (isGenerating) return;
  const input = document.getElementById("promptInput");
  const prompt = input.value.trim();
  if (!prompt) return;

  const codes = extractWorkflowCodes(prompt);
  if (codes) {
    isGenerating = true;
    document.getElementById("sendBtn").disabled = true;
    try {
      await startPaperWithCodes(codes, prompt);
    } catch (err) {
      addMessage("error", escapeHTML(err.message || "Could not retrieve codes."));
    } finally {
      isGenerating = false;
      document.getElementById("sendBtn").disabled = false;
    }
    return;
  }

  isGenerating = true;
  document.getElementById("sendBtn").disabled = true;

  addMessage("user", prompt);
  input.value = "";
  autoResizeTextarea();

  addLoadingMessage();

  try {
    const res = await fetch(`${API_URL}/generate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt: prompt, user_id: localStorage.getItem("user_id") || "guest" })
    });

    const data = await res.json();

    if (res.ok && data.result) {
      const cleaned = cleanPaperText(data.result);
      const wordCount = data.word_count || cleaned.split(/\\s+/).length;
      const pageCount = data.page_count || Math.max(1, Math.ceil(wordCount / 250));
      const htmlContent = markdownToHTML(cleaned);
      const paginatedHTML = createA4Pages(htmlContent, wordCount, pageCount);

      removeLoadingMessage();
      addMessage("paper", paginatedHTML);

      latestResultText = cleaned;
      toggleCopyButton(cleaned);
      activeChatHistory.push({ prompt, result: cleaned, isPaper: true });
      saveChatSession();
    } else {
      removeLoadingMessage();
      addMessage("error", "Error: " + escapeHTML(data.error || "Failed to generate paper. Please try again."));
    }
  } catch (e) {
    console.error(e);
    removeLoadingMessage();
    addMessage("error", "Network error. Please check your connection or server status.");
  } finally {
    isGenerating = false;
    document.getElementById("sendBtn").disabled = false;
  }
}

function addLoadingMessage() {
  const chatArea = document.getElementById("chatArea");
  const welcomeMsg = document.getElementById("welcomeMsg");
  if (welcomeMsg) welcomeMsg.remove();

  const container = document.createElement("div");
  container.className = "chat-msg";
  container.id = "loadingMessage";
  container.innerHTML = `
    <div class="loading-container">
      <div class="dot-loader">
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
      </div>
      <div class="loading-text">Generating your paper...</div>
    </div>
  `;

  chatArea.appendChild(container);
  chatArea.scrollTop = chatArea.scrollHeight;
}

function removeLoadingMessage() {
  const loading = document.getElementById("loadingMessage");
  if (loading) loading.remove();
}

function addMessage(role, content) {
  const chatArea = document.getElementById("chatArea");
  const welcomeMsg = document.getElementById("welcomeMsg");
  if (welcomeMsg) welcomeMsg.remove();

  const container = document.createElement("div");
  container.className = role === "user" ? "chat-msg user" : "chat-msg";

  if (role === "user") {
    container.innerText = content;
  } else if (role === "paper") {
    container.innerHTML = content;
  } else if (role === "error") {
    container.innerHTML = `
      <div style="background: rgba(239, 68, 68, 0.1); border: 1px solid rgba(239, 68, 68, 0.2); color: #f87171; padding: 16px 20px; border-radius: 10px; font-size: 14px;">
        <strong>Error:</strong> ${content}
      </div>
    `;
  }

  chatArea.appendChild(container);
  chatArea.scrollTop = chatArea.scrollHeight;
}

function extractWorkflowCodes(text){
  const source=String(text||"");
  const pm=source.match(/\bPROMPT(?:_CODE)?\s*[:=]\s*([A-Z0-9]{5})\b/i);
  const tm=source.match(/\bTOC(?:_CODE)?\s*[:=]\s*([A-Z0-9]{5})\b/i);
  if(pm&&tm)return {prompt_code:pm[1].toUpperCase(),toc_code:tm[1].toUpperCase()};
  const unique=[...new Set([...source.toUpperCase().matchAll(/\b[A-Z0-9]{5}\b/g)].map(m=>m[0]))];
  return unique.length===2?{prompt_code:unique[0],toc_code:unique[1]}:null;
}

async function workflowJSON(url, payload, fallback){
  const response=await fetch(`${API_URL}${url}`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  let data={};
  try{data=await response.json();}catch(_){throw new Error("The server returned an unreadable response.");}
  if(!response.ok)throw new Error(data.error||fallback||"The request failed.");
  return data;
}

function resetWorkflowView(){
  document.getElementById("chatArea").innerHTML="";
  activeChatHistory=[];
  activeSectionOrder=0;workflowArabicPage=1;workflowLastPage=1;
  tocGenerated=false;activePaperMerged=false;
}

async function startPaperWithCodes(codes,userPrompt){
  const userId=getWorkflowUserId();
  if(!userId)throw new Error("Please sign in with your account before opening a saved paper.");
  if(!codes||! /^[A-Z0-9]{5}$/.test(codes.prompt_code)||! /^[A-Z0-9]{5}$/.test(codes.toc_code))
    throw new Error("Enter both valid five-character prompt and TOC codes.");
  const data=await workflowJSON("/paper-start",{...codes,user_id:userId},"Could not start paper.");
  if(!data.project_id)throw new Error("The server did not return a saved paper project.");
  activePaperProjectId=data.project_id;
  activeTocCode=data.toc_code||codes.toc_code;
  activePromptCode=codes.prompt_code;
  activePaperTitle=String(data.title||"").trim();
  resetWorkflowView();
  // restore codes/title after reset
  activePaperProjectId=data.project_id;
  activeTocCode=data.toc_code||codes.toc_code;
  activePromptCode=codes.prompt_code;
  activePaperTitle=String(data.title||"").trim();
  activePaperMerged=Boolean(data.merged);
  if(userPrompt)addMessage("user",userPrompt);

  const savedSections=Array.isArray(data.sections)?data.sections:[];
  const prelimRow=savedSections.find(x=>Number(x.order_no)===0);
  const prelimSource = String(data.result || prelimRow?.content || "");
  const preliminary = prelimSource.startsWith("[[TEMPAPER_RICH_HTML]]")
    ? prelimSource
    : removeTocFromPreliminary(cleanPaperText(prelimSource));
  if(preliminary){
    addWorkflowSection({title:"Preliminary Pages",result:preliminary,order_no:0,project_id:data.project_id,toc_code:activeTocCode,kind:"preliminary"},true);
    activeChatHistory.push({prompt:userPrompt||"Opened saved paper",result:preliminary,isPaper:true,workflow:true,project_id:data.project_id,order_no:0,kind:"preliminary"});
  }

  const currentIndex=Number(data.current_index||0);
  if(currentIndex>=1){
    // The TOC is intentionally a display stage, not a paper_sections row.
    const tocData=await workflowJSON("/build-toc",{user_id:userId,prompt_code:activePromptCode},"Could not retrieve the saved table of contents.");
    if(!tocData.toc||tocData.toc_code!==activeTocCode)throw new Error("The saved table of contents does not match this paper project.");
    updateDisplayedTableOfContents(tocData.toc);
    tocGenerated=true;
  }

  for(const row of savedSections.filter(x=>Number(x.order_no)>0).sort((a,b)=>Number(a.order_no)-Number(b.order_no))){
    addWorkflowSection({title:row.title,result:row.content,order_no:row.order_no,project_id:data.project_id,toc_code:activeTocCode,kind:"chapter"});
    activeChatHistory.push({prompt:"Restored: "+(row.title||"Saved section"),result:row.content,isPaper:true,workflow:true,project_id:data.project_id,order_no:row.order_no,kind:"chapter"});
  }
  if(activePaperMerged){
    addWorkflowStatus("This project has already been merged. Inline Groq refinement is disabled; direct section edits remain available.");
    if(data.merged_content)renderMergedPaper(data.merged_content);
  } else if(currentIndex>=1 && !tocGenerated){
    throw new Error("The project was resumed but its saved table of contents could not be restored.");
  }
  if(savedSections.length)saveChatSession();
}

function tocRawToPlainText(tocText){
  /** Always recover clean plain-text TOC lines from plain, HTML, or RICH_HTML storage. */
  let raw = String(tocText || "");
  if (!raw.trim()) return "";
  const marker = "[[TEMPAPER_RICH_HTML]]";
  if (raw.startsWith(marker) || /<\/?(?:h[1-6]|p|div|span|br|ul|ol|li)\b/i.test(raw)) {
    const html = raw.startsWith(marker) ? raw.slice(marker.length) : raw;
    const tmp = document.createElement("div");
    tmp.innerHTML = html;
    // Prefer structured toc-row labels if present
    const rows = [...tmp.querySelectorAll(".toc-row")];
    if (rows.length) {
      return rows.map(row => {
        const label = (row.querySelector(".toc-label")?.textContent || row.textContent || "").replace(/\s+/g, " ").trim();
        const page = (row.querySelector(".toc-page")?.textContent || "").trim();
        if (!label) return "";
        return page ? `${label}  ........  ${page}` : label;
      }).filter(Boolean).join("\n");
    }
    // Block elements → one line each
    const blocks = [...tmp.querySelectorAll("h1,h2,h3,h4,p,li,div.toc-label")];
    if (blocks.length) {
      const lines = [];
      blocks.forEach(el => {
        if (el.closest && el.closest(".toc-row")) return; // already handled if mixed
        const t = (el.textContent || "").replace(/\s+/g, " ").trim();
        if (!t || /^table of contents$/i.test(t)) return;
        lines.push(t);
      });
      if (lines.length) return lines.join("\n");
    }
    return (tmp.textContent || "").replace(/\r/g, "").split(/\n+/).map(s => s.replace(/\s+/g, " ").trim()).filter(Boolean).join("\n");
  }
  return raw.replace(/\r/g, "");
}

function expandJammedTocText(tocText){
  /** Expand stored lines like "Conclusion ...... 9 Recommendations ...... 11" into one title per line. */
  const plain = tocRawToPlainText(tocText);
  if (!plain) return "";
  const endRe = /(conclusions?|recommendations?|references?|bibliography|works\s+cited|appendices|appendix|summary)(?:\s*(?:\.{2,}|…+)\s*([ivxlcdm\d]+))?/gi;
  const canon = (t) => {
    const low = String(t||"").toLowerCase().replace(/\s+/g," ").trim();
    if(low.startsWith("conclusion")) return "Conclusion";
    if(low.startsWith("recommendation")) return "Recommendations";
    if(low === "references") return "References";
    if(low === "bibliography") return "Bibliography";
    if(low === "works cited") return "Works Cited";
    if(low.startsWith("append")) return "Appendices";
    if(low === "summary") return "Summary";
    return t;
  };
  return plain.split(/\n/).map(line => {
    // First, expand jammed end-matter
    const hits = [];
    let m;
    const re = new RegExp(endRe.source, "gi");
    while((m = re.exec(line)) !== null){
      hits.push({title: canon(m[1]), page: (m[2]||"").trim()});
    }
    const distinct = [];
    hits.forEach(h => { if(!distinct.find(d => d.title === h.title)) distinct.push(h); });
    if(distinct.length >= 2){
      return distinct.map(h => h.page ? `${h.title}  ........  ${h.page}` : h.title).join("\n");
    }
    // Also expand jammed preliminary titles on one line (Cover Page Certification ... Abstract)
    const prelimRe = /(cover\s*page|certification(?:\s*\/\s*approval)?(?:\s*page)?|declaration|dedication|acknowledg(?:e)?ments?|abstract|list\s+of\s+(?:tables|figures|abbreviations|symbols)|table\s+of\s+contents)/gi;
    const pHits = [];
    let pm;
    const pre = new RegExp(prelimRe.source, "gi");
    while ((pm = pre.exec(line)) !== null) {
      pHits.push(pm[1].replace(/\s+/g, " ").trim());
    }
    if (pHits.length >= 3 && line.length > 80) {
      // Likely jammed prelims; split into separate lines (page number if present at end)
      const pageMatch = line.match(/\s+([ivxlcdm]+|\d+)\s*$/i);
      const page = pageMatch ? pageMatch[1] : "";
      return pHits.map(t => page ? `${t}  ........  ${page}` : t).join("\n");
    }
    return line;
  }).join("\n");
}

/** Merge freshly synced page numbers into the existing TOC line order (Edit source of truth for arrangement). */
function mergeTocPageUpdates(previousPlain, updatedPlain){
  const prev = expandJammedTocText(previousPlain || "");
  const next = expandJammedTocText(updatedPlain || "");
  if (!next.trim()) return prev;
  if (!prev.trim()) return next;

  const pageByKey = new Map();
  next.split(/\n/).forEach(line => {
    const p = parseTocLine(line.trim());
    if (!p.label) return;
    const key = p.label.toLowerCase().replace(/\s+/g, " ").trim();
    if (p.page) pageByKey.set(key, p.page);
  });

  const used = new Set();
  const merged = prev.split(/\n/).map(line => {
    const t = line.trim();
    if (!t) return line;
    const p = parseTocLine(t);
    if (!p.label) return line;
    const key = p.label.toLowerCase().replace(/\s+/g, " ").trim();
    used.add(key);
    const newPage = pageByKey.get(key);
    if (newPage) return `${p.label}  ........  ${newPage}`;
    // Keep previous page if any
    return p.page ? `${p.label}  ........  ${p.page}` : p.label;
  });

  // Append any new titles from the update that were not in the previous arrangement
  next.split(/\n/).forEach(line => {
    const p = parseTocLine(line.trim());
    if (!p.label) return;
    const key = p.label.toLowerCase().replace(/\s+/g, " ").trim();
    if (used.has(key)) return;
    used.add(key);
    merged.push(p.page ? `${p.label}  ........  ${p.page}` : p.label);
  });

  return merged.join("\n");
}

function updateDisplayedTableOfContents(tocText){
  if(!tocText)return;
  // Always store and render TOC as plain one-title-per-line text (never RICH_HTML).
  tocText = expandJammedTocText(tocText);
  tocGenerated=true;
  const existing=document.querySelector('#chatArea .chat-msg[data-kind="toc"]');
  if(existing){
    existing.dataset.raw=tocText;
    existing.dataset.kind = "toc";
    existing.dataset.title = existing.dataset.title || "Table of Contents";
    rerenderWorkflowSection(existing, tocText, {title: "Table of Contents", kind: "toc", startPage: 1});
    return;
  }
  addWorkflowSection({title:"Table of Contents",result:tocText,project_id:activePaperProjectId,toc_code:activeTocCode,kind:"toc"});
}

function workflowActionsHTML(kind){
  const merged = !!activePaperMerged;
  if(kind === "toc"){
    return `<button type="button" data-action="edit">Edit</button><button type="button" class="update-toc" data-action="update-toc">↻ Update TOC</button><button type="button" class="primary" data-action="next">Pull Next</button>`;
  }
  const resendDisabled = merged ? "disabled" : "";
  return `<label class="inline-edit-toggle"><input type="checkbox" data-action="inline-toggle" ${merged ? "disabled" : ""}> Inline Edit with Groq</label>` +
    `<button type="button" data-action="edit">Edit</button>` +
    `<button type="button" data-action="add-image" ${merged ? "disabled" : ""}>Add Image</button>` +
    `<details class="resend-menu">` +
      `<summary ${resendDisabled}>Resend</summary>` +
      `<div class="resend-panel">` +
        `<button type="button" data-action="resend-local" ${resendDisabled}>Update near image` +
          `<small>Only edit text that matches the figure caption</small></button>` +
        `<button type="button" data-action="resend-full" ${resendDisabled}>Refine chapter wording` +
          `<small>Improve selected wording while preserving the chapter and images</small></button>` +
      `</div>` +
    `</details>` +
    `<button type="button" class="primary" data-action="next">Pull Next</button>`;
}

/** Enable Pull Next only on the latest section; keep Edit/Resend/Add Image usable. */
function refreshWorkflowActionAvailability(){
  const cards = [...document.querySelectorAll('#chatArea .chat-msg[data-kind]')].filter(c => {
    const k = c.dataset.kind;
    return k && k !== "status";
  });
  cards.forEach((card, idx) => {
    const isLast = idx === cards.length - 1;
    card.querySelectorAll('.workflow-output-actions [data-action]').forEach(btn => {
      const action = btn.dataset.action;
      if(action === "inline-toggle"){
        btn.disabled = !!activePaperMerged;
        btn.checked = card.dataset.inlineEnabled === "true" && !activePaperMerged;
        return;
      }
      if(action === "next"){
        btn.disabled = !isLast || !!activePaperMerged;
        return;
      }
      if(action === "add-image" || action === "resend" || action === "resend-full"){
        btn.disabled = !!activePaperMerged;
        return;
      }
      if(action === "resend-local"){
        if (activePaperMerged) {
          btn.disabled = true;
          return;
        }
        const raw = card.dataset.raw || "";
        const hasFig = card.querySelector('.tp-figure:not([data-auto-image="1"])') || /class=["']?tp-figure["']?/.test(raw) && !/data-auto-image=["']1["']/.test(raw);
        btn.disabled = !hasFig;
        btn.title = hasFig ? "Only edit text that matches the figure caption" : "Add an image to this section first";
        return;
      }
      btn.disabled = false;
    });
    card.querySelectorAll('.resend-menu summary').forEach(s => {
      if (activePaperMerged) s.setAttribute('disabled', 'disabled');
      else s.removeAttribute('disabled');
    });
  });
}


let workflowDelegationReady = false;
function ensureWorkflowDelegation(){
  if(workflowDelegationReady) return;
  const chatArea = document.getElementById("chatArea");
  if(!chatArea) return;
  workflowDelegationReady = true;
  chatArea.addEventListener("click", (e) => {
    const btn = e.target.closest(".workflow-output-actions [data-action]");
    if(!btn || btn.dataset.action === "inline-toggle") return;
    if(btn.disabled) return;
    if(workflowBusy) return; // hard stop double-submit
    const container = btn.closest(".chat-msg");
    if(!container || !chatArea.contains(container)) return;
    e.preventDefault();
    e.stopPropagation();
    handleWorkflowAction(btn, container);
  });
  chatArea.addEventListener("click", (e) => {
    const placeholder = e.target.closest(".tp-image-placeholder");
    if (!placeholder) return;
    const container = placeholder.closest(".chat-msg");
    if (!container) return;
    e.preventDefault();
    // Open the same upload panel as Add Image, then immediately open the device file picker
    showImagePanel(container, placeholder);
    requestAnimationFrame(() => {
      const fileInput = document.getElementById("tpImageFile");
      if (fileInput) fileInput.click();
    });
  });
  chatArea.addEventListener("keydown", (e) => {
    if ((e.key !== "Enter" && e.key !== " ") || !e.target.closest(".tp-image-placeholder")) return;
    const placeholder = e.target.closest(".tp-image-placeholder");
    const container = placeholder.closest(".chat-msg");
    if (!container) return;
    e.preventDefault();
    showImagePanel(container, placeholder);
    requestAnimationFrame(() => {
      const fileInput = document.getElementById("tpImageFile");
      if (fileInput) fileInput.click();
    });
  });
  // Drag-and-drop onto AI image placeholders (same upload flow as Add Image)
  const isFileDrag = (e) => {
    const types = e.dataTransfer && e.dataTransfer.types;
    if (!types) return false;
    return [...types].includes("Files") || [...types].includes("application/x-moz-file");
  };
  chatArea.addEventListener("dragenter", (e) => {
    const ph = e.target.closest && e.target.closest(".tp-image-placeholder");
    if (!ph || !isFileDrag(e)) return;
    e.preventDefault();
    ph.classList.add("dragover");
  });
  chatArea.addEventListener("dragover", (e) => {
    const ph = e.target.closest && e.target.closest(".tp-image-placeholder");
    if (!ph || !isFileDrag(e)) return;
    e.preventDefault();
    e.dataTransfer.dropEffect = "copy";
    ph.classList.add("dragover");
  });
  chatArea.addEventListener("dragleave", (e) => {
    const ph = e.target.closest && e.target.closest(".tp-image-placeholder");
    if (!ph) return;
    if (ph.contains(e.relatedTarget)) return;
    ph.classList.remove("dragover");
  });
  chatArea.addEventListener("drop", (e) => {
    const ph = e.target.closest && e.target.closest(".tp-image-placeholder");
    if (!ph) return;
    e.preventDefault();
    e.stopPropagation();
    ph.classList.remove("dragover");
    const file = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (!file) return;
    const container = ph.closest(".chat-msg");
    if (!container) return;
    showImagePanel(container, ph, file);
  });
  chatArea.addEventListener("change", (e) => {
    const t = e.target;
    if(!t || t.dataset.action !== "inline-toggle") return;
    const container = t.closest(".chat-msg");
    if(!container) return;
    container.dataset.inlineEnabled = t.checked ? "true" : "false";
  });
}

function bindWorkflowButtons(container){
  ensureWorkflowDelegation();
  if(container){
    container.querySelectorAll('[data-action="inline-toggle"]').forEach(b => {
      b.checked = container.dataset.inlineEnabled === "true" && !activePaperMerged;
      b.disabled = !!activePaperMerged;
    });
  }
  refreshWorkflowActionAvailability();
}

/** Rebuild a section card from raw HTML with a FRESH action bar (never clone outerHTML). */
function rerenderWorkflowSection(container, raw, opts={}){
  let content = String(raw != null ? raw : (container.dataset.raw || ""));
  const kind = opts.kind || container.dataset.kind || "chapter";
  // TOC: always store/display the same plain lines Edit uses.
  if (kind === "toc") {
    content = expandJammedTocText(content);
  }
  container.dataset.raw = content;
  const title = opts.title || container.dataset.title || "Section";
  container.dataset.title = title;
  const startPage = Number(opts.startPage != null ? opts.startPage : (container.dataset.pageStart || 1));
  const words = content_plain_text_for_count(content).split(/\s+/).filter(Boolean).length;
  const heading = `<div data-section-heading style="font-weight:700;color:var(--text);margin:6px 0 10px">${escapeHTML(title)}</div>`;
  const actions = `<div class="workflow-output-actions">${workflowActionsHTML(kind)}</div>`;
  const pageOpts = {kind, startPage};
  if (kind === "toc") pageOpts.plainToc = content;
  container.innerHTML = heading + createA4Pages(workflowContentHTML(content), words, pageOpts) + actions;
  try { renumberRecommendationLists(container); } catch (_) {}
  container.dataset.pageCount = String(
    kind === "toc"
      ? (packTocPages(formatTOCHTMLFromPlain(content, {showHeading:false})).length || 1)
      : (paginateContent(workflowContentHTML(content)).length || 1)
  );
  // Figures must be re-bound after every innerHTML replace
  container.querySelectorAll(".tp-figure").forEach(fig => { delete fig.dataset.bound; });
  bindWorkflowButtons(container);
  bindFigureInteractions(container);
  latestResultText = content;
  if(typeof toggleCopyButton === "function") toggleCopyButton(content);
}

function addWorkflowStatus(message){
  const chatArea = document.getElementById("chatArea");
  if (!chatArea || !message) return;
  // Avoid duplicate chips from double-submit
  const last = chatArea.querySelector(".workflow-status:last-of-type");
  if (last && last.textContent === message) return;
  const el = document.createElement("div");
  el.className = "workflow-status";
  el.textContent = message;
  chatArea.appendChild(el);
}

function repairPipeTablesInHTML(html){
  // If rich HTML still contains raw markdown pipe tables (common when AI jammed rows),
  // convert those text nodes/paragraphs into proper <table class="tp-table"> blocks.
  const tmp = document.createElement("div");
  tmp.innerHTML = String(html || "");
  const looksLikeTableLine = (t) => {
    const s = String(t || "").trim();
    if (!s.includes("|")) return false;
    const pipes = (s.match(/\|/g) || []).length;
    return pipes >= 2 && (/^\|/.test(s) || /\|\s*$/.test(s) || pipes >= 3);
  };
  const isSep = (t) => /^\|?\s*:?-{2,}:?(?:\s*\|\s*:?-{2,}:?)+\s*\|?$/.test(String(t || "").trim());

  // Collect consecutive paragraphs / text blocks that form a markdown table
  const blocks = [...tmp.childNodes];
  let i = 0;
  while (i < blocks.length) {
    const node = blocks[i];
    if (!node || node.nodeType !== 1) { i++; continue; }
    // Skip existing tables
    if (node.matches && (node.matches("table") || node.matches(".tp-table-wrap") || node.querySelector("table"))) {
      i++; continue;
    }
    const text = (node.textContent || "").trim();
    if (!looksLikeTableLine(text) && !text.split("\n").some(looksLikeTableLine)) { i++; continue; }

    // Gather a run of table-looking siblings
    const run = [node];
    let j = i + 1;
    while (j < blocks.length) {
      const n2 = blocks[j];
      if (!n2) break;
      if (n2.nodeType === 3 && !String(n2.textContent || "").trim()) { j++; continue; }
      if (n2.nodeType !== 1) break;
      if (n2.matches && (n2.matches("table") || n2.matches(".tp-table-wrap"))) break;
      const t2 = (n2.textContent || "").trim();
      if (!t2) { run.push(n2); j++; continue; }
      if (looksLikeTableLine(t2) || isSep(t2) || t2.split("\n").some(looksLikeTableLine)) {
        run.push(n2); j++; continue;
      }
      break;
    }
    const combined = run.map(n => (n.textContent || "").trim()).filter(Boolean).join("\n");
    // Re-parse through markdownToHTML so jammed rows expand correctly
    const parsed = markdownToHTML(combined);
    if (parsed.includes("<table")) {
      const holder = document.createElement("div");
      holder.innerHTML = parsed;
      const first = run[0];
      const parent = first.parentNode;
      if (parent) {
        [...holder.childNodes].forEach(ch => parent.insertBefore(ch, first));
        run.forEach(n => n.remove());
      }
      // refresh blocks list after mutation
      blocks.splice(0, blocks.length, ...tmp.childNodes);
      i = 0;
      continue;
    }
    i = j;
  }
  return tmp.innerHTML;
}

/** Fix leftover #### headings and all-1. lists inside already-rendered rich HTML. */
function sanitizeRichHtmlDisplay(html) {
  const tmp = document.createElement("div");
  tmp.innerHTML = String(html || "");
  // Convert paragraphs/divs that still start with markdown hashes into real headings
  tmp.querySelectorAll("p, div, li, span").forEach(el => {
    if (el.closest("table, .tp-figure, .toc-lines")) return;
    const t = (el.textContent || "").trim();
    const hm = t.match(/^#{1,6}\s+(.+)$/);
    if (hm && el.children.length === 0) {
      const h = document.createElement("h3");
      h.textContent = hm[1];
      el.replaceWith(h);
    }
  });
  // Renumber runs of "1." paragraphs into 1,2,3…
  const blocks = [...tmp.children];
  let i = 0;
  while (i < blocks.length) {
    const el = blocks[i];
    const t = (el.textContent || "").trim();
    if (!/^1[.)]\s+\S/.test(t)) { i++; continue; }
    const run = [el];
    let j = i + 1;
    while (j < blocks.length) {
      const t2 = (blocks[j].textContent || "").trim();
      if (!t2) { j++; continue; }
      if (/^1[.)]\s+\S/.test(t2)) { run.push(blocks[j]); j++; continue; }
      break;
    }
    if (run.length >= 2) {
      run.forEach((node, idx) => {
        const first = node.childNodes[0];
        if (first && first.nodeType === 3 && /^1[.)]\s/.test(first.textContent)) {
          first.textContent = first.textContent.replace(/^1[.)]\s/, (idx + 1) + ". ");
        } else if (node.childNodes.length === 0 || (node.children.length === 0)) {
          node.textContent = (node.textContent || "").replace(/^(\s*)1[.)]\s/, "$1" + (idx + 1) + ". ");
        } else {
          node.innerHTML = node.innerHTML.replace(/^(\s*)1[.)]\s/, "$1" + (idx + 1) + ". ");
        }
      });
    }
    i = j;
  }
  return tmp.innerHTML;
}

function removeUnwantedDocumentClosings(value){
  return String(value||"")
    .replace(/<(p|div|h[1-6])\b[^>]*>\s*End of (?:Appendices|Preliminary(?: Pages)?)\.?\s*<\/\1>/gi,"")
    .replace(/^\s*End of (?:Appendices|Preliminary(?: Pages)?)\.?\s*$/gim,"");
}

function workflowContentHTML(value){
  const marker="[[TEMPAPER_RICH_HTML]]";
  const raw=String(value||"");
  if (raw.startsWith(marker)) {
    let html = removeUnwantedDocumentClosings(raw.slice(marker.length));
    // Repair any leftover pipe-markdown tables so PDF/Word get real grids
    if (/\|.+\|/.test(html) && !/<table[\s>]/i.test(html)) {
      html = repairPipeTablesInHTML(html);
    } else if (/\|.+\|/.test(html) && /<p[^>]*>\s*\|/.test(html)) {
      html = repairPipeTablesInHTML(html);
    }
    return sanitizeRichHtmlDisplay(html);
  }
  return markdownToHTML(removeUnwantedDocumentClosings(cleanPaperText(raw)));
}

function addWorkflowSection(data,isInitial=false){
  const chatArea=document.getElementById("chatArea"),container=document.createElement("div");
  container.className="chat-msg";
  const incoming = String(data.result || "");
  const content = incoming.startsWith("[[TEMPAPER_RICH_HTML]]")
    ? incoming
    : cleanPaperText(incoming);
  const words = data.word_count || content_plain_text_for_count(content).split(/\s+/).filter(Boolean).length;
  const kind=data.kind||(isInitial?"preliminary":"chapter");
  const start=kind==="preliminary"?1:workflowArabicPage;
  const isToc=kind==="toc";
  const actions=workflowActionsHTML(kind);
  container.innerHTML=`<div data-section-heading style="font-weight:700;color:var(--text);margin:6px 0 10px">${escapeHTML(data.title||"Generated section")}</div>${createA4Pages(workflowContentHTML(content),words,{kind,startPage:start})}<div class="workflow-output-actions">${actions}</div>`;
  try { renumberRecommendationLists(container); } catch (_) {}
  Object.assign(container.dataset,{title:data.title||"Generated section",raw:content,kind,projectId:String(data.project_id||activePaperProjectId||""),tocCode:data.toc_code||activeTocCode||"",pageStart:kind==="preliminary"?"i":String(start)});
  if(!isToc)container.dataset.orderNo=String(data.order_no??0);
  ensureWorkflowDelegation();
  bindWorkflowButtons(container);
  bindFigureInteractions(container);
  chatArea.appendChild(container);chatArea.scrollTop=chatArea.scrollHeight;
  const pageCount=paginateContent(workflowContentHTML(content)).length||1;
  container.dataset.pageCount=String(pageCount);
  if(kind==="preliminary")workflowArabicPage=1;
  else if(kind!=="toc")workflowArabicPage=Math.max(workflowArabicPage,start+pageCount);
  workflowLastPage=workflowArabicPage;
  activeSectionOrder=Math.max(activeSectionOrder,Number(data.order_no||0));
  latestResultText=content;toggleCopyButton(content);
  refreshWorkflowActionAvailability();
}

function showSectionEditor(container){
  if(container.querySelector(".workflow-editor"))return;
  const editor=document.createElement("div");editor.className="workflow-editor";
  const toolbar=document.createElement("div");toolbar.className="rich-editor-toolbar";toolbar.setAttribute("role","toolbar");toolbar.setAttribute("aria-label","Document formatting");
  const area=document.createElement("div");area.className="rich-edit-area";area.contentEditable="true";area.spellcheck=true;area.setAttribute("role","textbox");area.setAttribute("aria-multiline","true");area.setAttribute("aria-label","Edit formatted academic section");
  let rawValue=container.dataset.raw||"";
  if(container.dataset.kind==="toc") rawValue=expandJammedTocText(rawValue);
  if(container.dataset.kind==="toc"){
    area.textContent=rawValue;
    area.style.whiteSpace="pre-wrap";
    area.style.textAlign="left";
  }else{
    area.innerHTML=workflowContentHTML(rawValue);
  }
  const addTool=(label,command,title)=>{
    const b=document.createElement("button");b.type="button";b.textContent=label;b.title=title||label;
    b.addEventListener("mousedown",e=>e.preventDefault());
    b.addEventListener("click",()=>{area.focus();document.execCommand(command,false,null);});toolbar.appendChild(b);
  };
  if(container.dataset.kind!=="toc"){
    addTool("B","bold","Bold");addTool("I","italic","Italic");addTool("U","underline","Underline");
    addTool("• List","insertUnorderedList","Bulleted list");addTool("1. List","insertOrderedList","Numbered list");
    addTool("Justify","justifyFull","Justify text");
    const size=document.createElement("select");size.setAttribute("aria-label","Font size");
    [["Font size",""],["10 pt","2"],["11 pt","3"],["12 pt","4"],["14 pt","5"],["16 pt","6"],["18 pt","7"]].forEach(([label,value])=>{const o=document.createElement("option");o.textContent=label;o.value=value;size.appendChild(o);});
    size.addEventListener("change",()=>{if(!size.value)return;area.focus();document.execCommand("fontSize",false,size.value);size.value="";});toolbar.appendChild(size);
  }
  const actions=document.createElement("div");actions.className="editor-actions";
  const cancel=document.createElement("button");cancel.type="button";cancel.textContent="Cancel";cancel.onclick=()=>editor.remove();
  const commit=document.createElement("button");commit.type="button";commit.className="primary";commit.textContent="Commit Edit";commit.onclick=()=>commitWorkflowEdit(container,container.dataset.kind==="toc"?area.innerText:"[[TEMPAPER_RICH_HTML]]"+area.innerHTML,commit);
  actions.append(cancel,commit);editor.append(toolbar,area,actions);container.appendChild(editor);area.focus();
}

async function commitWorkflowEdit(container,value,button){
  const userId=getWorkflowUserId(),projectId=container.dataset.projectId,orderNo=Number(container.dataset.orderNo||0),kind=container.dataset.kind;
  if(!userId||!projectId)throw new Error("This section is not linked to a saved project.");
  if(!String(value||"").trim()){alert("Section cannot be empty.");return;}
  button.disabled=true;button.textContent="Saving…";
  try{
    const action=kind==="toc"?"edit_toc":"edit";
    // TOC commits must stay plain text — never send RICH_HTML or DOM markup to the server.
    const contentToSave = kind === "toc" ? expandJammedTocText(value) : value;
    const payload={user_id:userId,project_id:projectId,action,order_no:orderNo,content:contentToSave,inline_enabled:kind!=="toc" && !activePaperMerged && container.dataset.inlineEnabled==="true"};
    const d=await workflowJSON("/pull-next",payload,"Could not save the edit.");
    const saved=d.result||contentToSave;
    if(kind==="toc"){
      activeTocCode=activeTocCode||d.toc_code;
      container.querySelector(".workflow-editor")?.remove();
      updateDisplayedTableOfContents(saved);
    }else{
      container.querySelector(".workflow-editor")?.remove();
      rerenderWorkflowSection(container, saved, {title: d.title || container.dataset.title, kind});
      if(activePaperMerged){
        const refreshed=await workflowJSON("/paper-start",{user_id:userId,prompt_code:activePromptCode,toc_code:activeTocCode},"The section was saved, but the merged view could not be refreshed.");
        if(refreshed.merged_content)renderMergedPaper(refreshed.merged_content);
        addWorkflowStatus("Section saved directly. The merged export has been synchronized by the server.");
      }
    }
    latestResultText=saved;toggleCopyButton(saved);
    addWorkflowStatus(d.message||"Changes saved successfully.");
  }catch(err){alert(err.message||"Could not save the edit.");}
  finally{button.disabled=false;button.textContent="Commit Edit";}
}

async function updateCurrentTOC(button,container){
  const userId=getWorkflowUserId();if(!userId||!activeTocCode)throw new Error("This TOC is not linked to a signed-in paper.");
  button.disabled=true;button.textContent="Updating…";
  try{
    const map={};
    const sectionStartKeys=new Set();
    const mergedRoot=document.getElementById("mergedPagesRoot");
    if(mergedRoot){
      // IMPORTANT: after merge, the merged A4 pages are the authoritative layout.
      // Never calculate TOC entries from the pre-merge section cards: their page
      // starts can differ from the final continuous document.
      [...mergedRoot.querySelectorAll(":scope > .a4-page")].forEach((page, pageIndex)=>{
        if(page.classList.contains("toc-page")) return;
        const shown=(page.querySelector(".page-number")?.textContent||"").trim();
        // Every merged page carries its source section identity. Register the
        // section start from that metadata first; this applies identically to
        // chapters, Conclusion, Recommendations, References and Appendices.
        const sectionTitle=(page.dataset.sectionTitle||"").trim();
        const sectionPageIndex=Number(page.dataset.sectionPageIndex||0);
        if(sectionTitle && sectionPageIndex===0 && shown){
          const endKind = isStrictEndMatterTitle(sectionTitle) || isEndMatterLabel(sectionTitle);
          map[sectionTitle]={
            page_start:shown,
            page_count:Number(page.dataset.sectionPageCount||1),
            kind: endKind ? "end-matter" : "chapter",
            source:"merged-section-start",
            page_index:pageIndex
          };
          sectionStartKeys.add(sectionTitle.toLocaleLowerCase());
          // Register only THIS section's canonical end-matter name (never map other end-matter titles to the same page).
          if (endKind) {
            const aliases = splitJammedEndMatterLabel(sectionTitle);
            if (aliases.length === 1) {
              const alias = aliases[0];
              if (!map[alias]) {
                map[alias]={page_start:shown,page_count:Number(page.dataset.sectionPageCount||1),kind:"end-matter",source:"merged-section-start",page_index:pageIndex};
              }
              sectionStartKeys.add(alias.toLocaleLowerCase());
            }
          }
        }
        // Pages without a printed page number cannot contribute heading or
        // figure entries, but their section identity has still been checked.
        if(!shown) return;
        const headings=[...page.querySelectorAll("h1,h2,h3")];
        headings.forEach(h=>{
          const heading=(h.textContent||"").replace(/\s+/g," ").trim();
          if(!heading || heading.length>160) return;
          // Never let in-body headings overwrite a section-start already recorded.
          if(sectionStartKeys.has(heading.toLocaleLowerCase())) return;
          const isEnd=isStrictEndMatterTitle(heading);
          // Only record strict end-matter titles or normal chapter/subheadings —
          // skip long prose that merely contains the word "conclusion".
          if(isEnd || !isEndMatterLabel(heading)) {
            map[heading]={page_start:shown,page_count:1,kind:isEnd?"end-matter":"chapter",source:"merged-page",page_index:pageIndex};
          }
        });
        // Some older generated sections contain their title as a plain paragraph.
        page.querySelectorAll("p,strong").forEach(node=>{
          const heading=(node.textContent||"").replace(/\s+/g," ").trim();
          if(!isStrictEndMatterTitle(heading)) return;
          if(sectionStartKeys.has(heading.toLocaleLowerCase())) return;
          map[heading]={page_start:shown,page_count:1,kind:"end-matter",source:"merged-page",page_index:pageIndex};
        });
      });
    }else{
      // Before merge, derive Arabic pagination from section cards sorted by order_no
      // (never raw DOM order). Recalculating the running page cursor prevents all
      // end-matter rows inheriting one number after Appendices is generated.
      let arabicCursor=1;
      const cards=[...document.querySelectorAll('#chatArea .chat-msg[data-order-no]')]
        .filter(el=>el.dataset.kind!=="toc")
        .sort((a,b)=>Number(a.dataset.orderNo||0)-Number(b.dataset.orderNo||0));
      cards.forEach(el=>{
        const title=(el.dataset.title||"").trim();
        const kind=el.dataset.kind||"chapter";
        const isPre=kind==="preliminary" && !isStrictEndMatterTitle(title) && !isEndMatterLabel(title);
        const pages=[...el.querySelectorAll('.pages-container > .a4-page')];
        // pageCount is recorded when the card is rendered. Retain it as a
        // fallback if a rerender/editor leaves the page nodes temporarily absent.
        const recordedPageCount=Math.max(1,Number(el.dataset.pageCount||0));
        const sectionPageCount=pages.length||recordedPageCount;
        const orderNo=Number(el.dataset.orderNo||0);
        if(isPre){
          map[title||`Section ${orderNo}`]={order_no:orderNo,page_start:"i",page_count:sectionPageCount,kind:"preliminary",source:"section-start"};
          pages.forEach((page,pi)=>{
            const hStart=pi===0?"":romanNumber(pi+1);
            page.querySelectorAll('h1,h2,h3').forEach(h=>{
              const heading=(h.textContent||"").replace(/\s+/g," ").trim();
              if(heading)map[heading]={order_no:orderNo,page_start:hStart,page_count:1,kind:"preliminary"};
            });
          });
          return;
        }
        const sectionStart=arabicCursor;
        const sectionLabel=title||`Section ${orderNo}`;
        const endKind = isStrictEndMatterTitle(sectionLabel) || isEndMatterLabel(sectionLabel);
        map[sectionLabel]={
          order_no:orderNo,
          page_start:String(sectionStart),
          page_count:sectionPageCount,
          kind: endKind ? "end-matter" : "chapter",
          source:"section-start"
        };
        sectionStartKeys.add(sectionLabel.toLocaleLowerCase());
        // Only this section's own canonical name — never assign other end-matter titles the same start page.
        if (endKind) {
          const aliases = splitJammedEndMatterLabel(sectionLabel);
          if (aliases.length === 1) {
            const alias = aliases[0];
            if (!map[alias]) {
              map[alias]={order_no:orderNo,page_start:String(sectionStart),page_count:sectionPageCount,kind:"end-matter",source:"section-start"};
            }
            sectionStartKeys.add(alias.toLocaleLowerCase());
          }
        }
        pages.forEach(page=>{
          const pageNumber=String(arabicCursor++);
          page.querySelectorAll('h1,h2,h3').forEach(h=>{
            const heading=(h.textContent||"").replace(/\s+/g," ").trim();
            if(!heading||heading.length>160)return;
            if(sectionStartKeys.has(heading.toLocaleLowerCase())) return;
            const isEnd=isStrictEndMatterTitle(heading);
            // Subheadings always recorded; loose end-matter words inside prose are ignored.
            if(isEnd || !isEndMatterLabel(heading)) {
              map[heading]={order_no:orderNo,page_start:pageNumber,page_count:1,kind:isEnd?"end-matter":"chapter"};
            }
          });
          page.querySelectorAll('p,strong').forEach(node=>{
            const heading=(node.textContent||"").replace(/\s+/g," ").trim();
            if(!isStrictEndMatterTitle(heading))return;
            if(sectionStartKeys.has(heading.toLocaleLowerCase()))return;
            // Do not overwrite a section-start page with a later in-body occurrence.
            if(!map[heading]) map[heading]={order_no:orderNo,page_start:pageNumber,page_count:1,kind:"end-matter"};
          });
        });
        if(!pages.length){
          // Without rendered page nodes, still reserve this section's recorded
          // number of pages so every following section gets a distinct start.
          arabicCursor += sectionPageCount;
        }
      });
    }
    // Include current figures so LOF page numbers stay aligned
    const figs = collectAllFigures();
    figs.forEach(f => {
      const key = f.label || "";
      if (!key) return;
      if (!map[key]) map[key] = { page_start: f.page || "", page_count: 1, kind: "figure" };
      const full = f.caption ? `${f.label}: ${f.caption}` : f.label;
      if (full && !map[full]) map[full] = { page_start: f.page || "", page_count: 1, kind: "figure" };
    });
    // Remember the arrangement Edit uses (plain lines) before applying server page updates.
    const previousPlain = expandJammedTocText(container.dataset.raw || "");
    const d=await workflowJSON("/sync-toc-pages",{user_id:userId,toc_code:activeTocCode,page_map:map},"Could not update table of contents.");
    if(!d.toc)throw new Error("The server did not return an updated table of contents.");
    // Keep the same line order as Edit; only refresh page numbers that the live map found.
    let tocText = mergeTocPageUpdates(previousPlain, d.toc);
    // Keep main-work structure: strip old LOT/LOF blocks, then re-insert both
    // (List of Tables, then List of Figures) before the first chapter — same as refreshListOfFigures.
    const tables = (typeof collectAllTables === "function") ? collectAllTables() : [];
    const lotPlain = (typeof buildListOfTablesPlain === "function") ? buildListOfTablesPlain(tables) : "";
    const lofPlain = buildListOfFiguresPlain(figs);
    if (lotPlain || lofPlain) {
      const lines = tocText.split(/\n/);
      const cleaned = [];
      let skip = false;
      for (const line of lines) {
        const t = line.trim();
        if (/^list of (figures|tables)\b/i.test(t)) { skip = true; continue; }
        if (skip) {
          if (/^(list of (figures|tables|abbreviations)|chapter\b|conclusion|recommendations?|references?|appendix|appendices|certification|declaration|dedication|acknowledg|abstract)\b/i.test(t)) {
            skip = false;
          } else if (/^(?:Fig\.?|Figure|Table|Tbl\.?)\s*\d/i.test(t) || /\.{2,}/.test(t)) {
            continue;
          } else if (t === "") {
            continue;
          } else {
            skip = false;
          }
        }
        if (!skip) cleaned.push(line);
      }
      const blocks = [];
      if (lotPlain) blocks.push(...lotPlain.split("\n"), "");
      if (lofPlain) blocks.push(...lofPlain.split("\n"), "");
      let insertAt = cleaned.findIndex(l => /^chapter\s+/i.test(l.trim()));
      if (insertAt < 0) insertAt = cleaned.length;
      const ab = cleaned.findIndex(l => /^list of abbreviations\b/i.test(l.trim()));
      if (ab >= 0) {
        insertAt = ab + 1;
        while (insertAt < cleaned.length && cleaned[insertAt].trim() && !/^(list of|chapter\s+)/i.test(cleaned[insertAt].trim())) insertAt++;
      }
      cleaned.splice(insertAt, 0, "", ...blocks);
      tocText = cleaned.join("\n").replace(/\n{3,}/g, "\n\n").trim();
    }
    updateDisplayedTableOfContents(tocText);
    // Refresh LOF/LOT on the TOC card from live figures/tables (authoritative main-work structure)
    try { await refreshListOfFigures(); } catch (_) {}
    // Re-render merged document LAST so its TOC matches the main-work TOC card exactly
    const mergedOutput=document.getElementById("mergedPaperOutput");
    if(mergedOutput){
      const mergedRaw=mergedOutput.dataset.mergedContent||"";
      renderMergedPaper(mergedRaw);
    }
  }finally{button.disabled=false;button.textContent="↻ Update TOC";}
}

function showMergeControl(){
  if(activePaperMerged||document.getElementById("mergePaperBtn"))return;
  const holder=document.createElement("div");holder.className="workflow-status";holder.id="mergePaperControl";
  holder.innerHTML=`All saved sections have been generated. <button class="workflow-merge-btn" id="mergePaperBtn" type="button">Merge Complete Paper</button>`;
  document.getElementById("chatArea").appendChild(holder);
  document.getElementById("mergePaperBtn").addEventListener("click",mergeCurrentPaper);
}

async function mergeCurrentPaper(){
  const button=document.getElementById("mergePaperBtn");const userId=getWorkflowUserId();
  if(!button||!userId||!activePaperProjectId)return;
  button.disabled=true;button.textContent="Merging…";
  try{
    const d=await workflowJSON("/merge-paper",{user_id:userId,project_id:activePaperProjectId},"Could not merge the paper.");
    if(!d.merged||!d.merged_content)throw new Error("The server did not confirm a complete merged document.");
    activePaperMerged=true;button.textContent="Paper Merged";
    // Apply the server's final Groq-edited section text to the existing cards before
    // building the merged page view, so the visible paper matches the saved export.
    if(Array.isArray(d.edited_sections)){
      d.edited_sections.forEach(item=>{
        const card=[...document.querySelectorAll('#chatArea .chat-msg[data-kind]')]
          .find(el=>Number(el.dataset.orderNo||0)===Number(item.order_no));
        if(card && typeof item.content==="string"){
          rerenderWorkflowSection(card,item.content,{title:item.title||card.dataset.title,kind:card.dataset.kind||"chapter"});
        }
      });
    }
    document.querySelectorAll('#chatArea .inline-edit-toggle input').forEach(input=>{input.checked=false;input.disabled=true;});
    document.querySelectorAll('#chatArea [data-action="resend"]').forEach(b=>b.disabled=true);
    addWorkflowStatus(d.message||"Paper merged. Inline Groq refinement is now disabled.");
    renderMergedPaper(d.merged_content);
    const tocCard=document.querySelector('#chatArea .chat-msg[data-kind="toc"]');
    const tocButton=tocCard?.querySelector('[data-action="update-toc"]');
    if(tocCard&&tocButton){
      try{
        await updateCurrentTOC(tocButton,tocCard);
        // updateCurrentTOC already refreshes LOT/LOF and re-renders the merged view
        addWorkflowStatus("TOC synchronized to match the main workspace (including List of Tables and List of Figures).");
      }catch(syncError){
        addWorkflowStatus("Paper merged, but automatic TOC synchronization needs attention: "+(syncError.message||"unknown error"));
        // Best-effort: still try to inject LOT/LOF and refresh merge from the live TOC card
        try { await refreshListOfFigures(); } catch (_) {}
        try {
          const mergedOutput=document.getElementById("mergedPaperOutput");
          if(mergedOutput) renderMergedPaper(mergedOutput.dataset.mergedContent||"");
        } catch (_) {}
      }
    } else {
      // No TOC card control — still refresh LOT/LOF if possible
      try { await refreshListOfFigures(); } catch (_) {}
      try {
        const mergedOutput=document.getElementById("mergedPaperOutput");
        if(mergedOutput) renderMergedPaper(mergedOutput.dataset.mergedContent||"");
      } catch (_) {}
    }
  }catch(err){button.disabled=false;button.textContent="Merge Complete Paper";alert(err.message||"Merge failed.");}
}

function renderMergedPaper(value){
  // Reuse the saved section cards as the source of truth: do not flatten the
  // paper into one HTML stream and paginate it again.
  const old=document.getElementById("mergedPaperOutput");if(old)old.remove();
  const wrap=document.createElement("div");wrap.className="chat-msg";wrap.id="mergedPaperOutput";wrap.dataset.mergedContent=String(value||"");
  const title=document.createElement("div");title.className="merged-paper-heading";
  title.textContent="Complete Merged Term Paper";wrap.appendChild(title);
  const pages=document.createElement("div");pages.className="merged-pages";pages.id="mergedPagesRoot";
  const cards=[...document.querySelectorAll('#chatArea .chat-msg[data-kind]')]
    .filter(card=>card.dataset.kind!=="toc" && card.dataset.kind!=="status" && card.querySelector(".pages-container"));
  let arabicPage=1,romanPage=1;
  cards.forEach(card=>{
    const kind=card.dataset.kind;
    const sectionTitle=String(card.dataset.title||"").trim();
    const sectionPageCount=card.querySelectorAll(".pages-container > .a4-page").length||Number(card.dataset.pageCount||1)||1;
    [...card.querySelectorAll(".pages-container > .a4-page")].forEach((source,index)=>{
      const page=source.cloneNode(true);page.classList.add("merged-page");
      page.dataset.sectionTitle=sectionTitle;
      page.dataset.sectionPageIndex=String(index);
      page.dataset.sectionPageCount=String(sectionPageCount);
      page.querySelectorAll(".page-number").forEach(n=>{
        if(kind==="preliminary"){
          n.textContent=index===0?"":romanNumber(index);
          romanPage=index+1; // next roman after this page
        } else {
          n.textContent=String(arabicPage++);
        }
      });
      pages.appendChild(page);
    });
  });
  // Add the saved TOC after preliminary pages and before the first chapter.
  const tocCard=document.querySelector('#chatArea .chat-msg[data-kind="toc"]');
  if(tocCard){
    const tocPages=[...tocCard.querySelectorAll(".pages-container > .a4-page")];
    const firstBody=pages.querySelector(".body-page");
    tocPages.forEach((source,index)=>{
      const page=source.cloneNode(true);page.classList.add("merged-page");
      page.querySelectorAll(".page-number").forEach(n=>n.textContent=romanNumber(romanPage++));
      if(firstBody)pages.insertBefore(page,firstBody);else pages.appendChild(page);
    });
  }
  if(!pages.children.length){
    // Legacy fallback for merged records whose sections are not loaded in the view.
    const marker="[[TEMPAPER_RICH_HTML]]",raw=String(value||"");
    const html=raw.startsWith(marker)?raw.slice(marker.length):markdownToHTML(cleanPaperText(raw));
    const fallback=document.createElement("div");
    fallback.innerHTML=createA4Pages(html,html.replace(/<[^>]*>/g," ").split(/\s+/).filter(Boolean).length,{kind:"normal",startPage:1});
    fallback.querySelectorAll(".document-stats").forEach(n=>n.remove());
    fallback.querySelectorAll(".pages-container > .a4-page").forEach(n=>pages.appendChild(n));
  }
  wrap.appendChild(pages);
  const note=document.createElement("div");note.className="workflow-merged-note";
  note.textContent="Merged document. Inline Groq refinement is disabled. Individual section edits remain saved through the existing backend.";
  wrap.appendChild(note);

  // Download PDF / Word buttons
  const bar=document.createElement("div");
  bar.className="merged-download-bar";
  bar.innerHTML=`
    <span class="download-label">Export complete paper</span>
    <button type="button" class="merged-download-btn" id="downloadMergedDocxBtn" title="Download as Microsoft Word">
      <svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
      Download as Word (.docx)
    </button>
    <button type="button" class="merged-download-btn primary" id="downloadMergedPdfBtn" title="Download as PDF">
      <svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
      Download as PDF
    </button>
  `;
  wrap.appendChild(bar);
  document.getElementById("chatArea").appendChild(wrap);
  // Always export a clean academic document (no Monkey Scout footer / branding choice).
  document.getElementById("downloadMergedPdfBtn")?.addEventListener("click", async () => {
    await downloadMergedAsPDF(false);
  });
  document.getElementById("downloadMergedDocxBtn")?.addEventListener("click", async () => {
    await downloadMergedAsDocx(false);
  });
}

function getMergedExportTitle(){
  // Prefer the saved term-paper topic, never prompt/TOC codes.
  let base = String(activePaperTitle || "").trim();
  if (!base || /^(prompt|toc)\b/i.test(base) || /^[A-Z0-9]{5}(\s+[A-Z0-9]{5})?$/.test(base)) {
    const heading = (document.querySelector("#mergedPaperOutput .merged-paper-heading")?.textContent || "").trim();
    if (heading && !/^complete merged/i.test(heading)) base = heading;
  }
  if (!base) {
    const fromHistory = (Array.isArray(activeChatHistory) ? activeChatHistory.find(h => h && h.workflow && (h.title || h.prompt)) : null);
    if (fromHistory) {
      base = String(fromHistory.title || fromHistory.prompt || "").replace(/^Pull Next:\s*/i, "").trim();
    }
  }
  if (!base || /prompt\s*:|toc\s*:/i.test(base) || /^[A-Z0-9_]{5,20}$/.test(base.replace(/\s+/g, "_"))) {
    base = "Complete Term Paper";
  }
  return String(base)
    .replace(/[\\/:*?"<>|]+/g, "")
    .replace(/\s+/g, " ")
    .trim()
    .replace(/\s/g, "_")
    .slice(0, 100) || "Complete_Term_Paper";
}

/** A heading that should start its own export page. A bare "Appendices" title does not. */
function isExportPageHeading(text) {
  const t = String(text || "").replace(/\s+/g, " ").trim();
  if (!t || /^appendices$/i.test(t)) return false;
  return /^(cover\s*page|title\s*page|certification|approval|declaration|dedication|acknowledgements?|abstract|table\s*of\s*contents|list\s*of\s*(figures|tables|abbreviations|symbols)|chapter\s+\d+|chapter\s+[ivxlcdm]+|conclusions?|recommendations?|references?|bibliography|appendix(?:\s+[a-z0-9]+)?)\b/i.test(t);
}

/** Word/PDF-safe page break marker. */
function exportPageBreakHTML(){
  return '<div class="export-pagebreak" style="page-break-after:always;break-after:page;height:0;margin:0;padding:0;line-height:0;font-size:0;"></div>';
}

/**
 * One break per real section. Drops empty wrappers (they were printing as blank
 * pages) and keeps a title-only "Appendices" heading on the first appendix page.
 * Also lets long lists continue on the same page instead of jumping ahead.
 */
function collapseExportLayout(root) {
  if (!root) return;
  root.querySelectorAll(".export-pagebreak").forEach(node => node.remove());
  const mergeLists = (host) => {
    const kids = [...host.children];
    for (let i = 0; i < kids.length; i++) {
      const el = kids[i];
      if (!el || !el.tagName || (el.tagName !== "OL" && el.tagName !== "UL")) continue;
      for (let j = i + 1; j < kids.length; j++) {
        const nxt = kids[j];
        if (!nxt || !nxt.tagName) break;
        if (nxt.tagName === el.tagName) {
          while (nxt.firstChild) el.appendChild(nxt.firstChild);
          nxt.remove();
          continue;
        }
        if (nxt.tagName === "P" && !(nxt.textContent || "").replace(/\s+/g, "").length) {
          const after = kids[j + 1];
          if (after && after.tagName === el.tagName) {
            nxt.remove();
            continue;
          }
        }
        break;
      }
    }
  };
  mergeLists(root);
  root.querySelectorAll("div, section").forEach(mergeLists);
  const sections = [...root.querySelectorAll(":scope > .export-section")];
  sections.forEach((sec, index) => {
    const text = (sec.textContent || "").replace(/\s+/g, " ").trim();
    if (!text) {
      sec.remove();
      return;
    }
    if (!/^appendices$/i.test(text)) return;
    const next = sections[index + 1];
    if (!next || !next.isConnected) return;
    const nextName = ((next.getAttribute("data-section") || "") + " " + (next.textContent || "").slice(0, 80)).replace(/\s+/g, " ").trim();
    if (!/^appendix\b/i.test(nextName)) return;
    const heading = sec.querySelector("h1, h2, h3") || sec.firstElementChild;
    const host = next.querySelector(".a4-content") || next;
    if (heading) host.insertBefore(heading, host.firstChild);
    sec.remove();
  });
  root.querySelectorAll("[style]").forEach(el => {
    if (el.closest(".tp-figure, .export-toc-table")) return;
    const cleaned = (el.getAttribute("style") || "")
      .replace(/(?:page-break-before|page-break-after|break-before|break-after)\s*:\s*[^;]+;?/gi, "")
      .replace(/(?:page-break-inside|break-inside)\s*:\s*avoid\s*;?/gi, "");
    if (cleaned.trim()) el.setAttribute("style", cleaned.trim());
    else el.removeAttribute("style");
  });
}

/**
 * Convert a live .toc-row into a 2-column table so Word keeps the title and
 * page number on the same line without gluing them together.
 */
function exportTocRowsAsTable(container){
  const rows = [...container.querySelectorAll(".toc-row")];
  if (!rows.length) return null;
  const table = document.createElement("table");
  table.setAttribute("class", "export-toc-table");
  table.setAttribute("style", "width:100%;border-collapse:collapse;margin:6pt 0 12pt;table-layout:fixed;");
  rows.forEach(row => {
    let label = (row.querySelector(".toc-label")?.textContent || row.textContent || "").replace(/\s+/g, " ").trim();
    label = label.replace(/^#+\s*/, "").replace(/^\*\*\s*|\s*\*\*$/g, "");
    const page = (row.querySelector(".toc-page")?.textContent || "").replace(/\s+/g, " ").trim();
    if (!label) return;
    const tr = document.createElement("tr");
    const tdL = document.createElement("td");
    const tdP = document.createElement("td");
    tdL.setAttribute("style", "text-align:left;padding:2pt 8pt 2pt 0;border:none;width:85%;vertical-align:baseline;");
    tdP.setAttribute("style", "text-align:right;padding:2pt 0;border:none;width:15%;vertical-align:baseline;white-space:nowrap;");
    tdL.textContent = label;
    tdP.textContent = page;
    tr.appendChild(tdL);
    tr.appendChild(tdP);
    table.appendChild(tr);
  });
  return table;
}

/**
 * Build a clean linear document from merged A4 pages.
 * - One major section per page break (cover, prelims, TOC, each chapter, end matter)
 * - TOC rows become real tables (title | page) for Word
 * - Editor chrome removed
 */
function buildMergedExportDocument(){
  let source = document.getElementById("mergedPagesRoot");
  // Fallback: build a temporary merge root from on-screen section cards
  if (!source || !source.querySelector(".a4-page, .merged-page")) {
    const tmp = document.createElement("div");
    tmp.id = "mergedPagesRoot-fallback";
    const cards = [...document.querySelectorAll("#chatArea .chat-msg[data-kind]")]
      .filter(card => card.dataset.kind !== "status" && card.querySelector(".pages-container .a4-page"));
    // Order: preliminary → toc → chapters/end matter
    const orderRank = (k) => k === "preliminary" ? 0 : k === "toc" ? 1 : 2;
    cards.sort((a, b) => orderRank(a.dataset.kind) - orderRank(b.dataset.kind) || Number(a.dataset.orderNo || 0) - Number(b.dataset.orderNo || 0));
    cards.forEach(card => {
      const sectionTitle = String(card.dataset.title || "").trim();
      card.querySelectorAll(".pages-container > .a4-page").forEach(sourcePage => {
        const page = sourcePage.cloneNode(true);
        page.classList.add("merged-page");
        page.dataset.sectionTitle = sectionTitle;
        if (card.dataset.kind === "toc") page.classList.add("toc-page");
        tmp.appendChild(page);
      });
    });
    if (!tmp.querySelector(".a4-page, .merged-page")) {
      throw new Error("No paper pages found to export. Generate sections (and Merge if available), keep them on screen, then try Download again.");
    }
    source = tmp;
  }

  const doc = document.createElement("div");
  doc.id = "merged-export-root";
  doc.setAttribute("style", "background:#ffffff;color:#1e293b;font-family:'Times New Roman',Times,serif;font-size:12pt;line-height:1.15;");

  const pages = [...source.querySelectorAll(".a4-page, .merged-page")];
  // De-dupe if a node matches both classes
  const seen = new Set();
  const uniquePages = pages.filter(p => {
    if (seen.has(p)) return false;
    seen.add(p);
    return true;
  });
  if (!uniquePages.length) throw new Error("No merged pages found to export.");

  // Academic page structure (clean, not aggressive):
  // - Group pages that belong to the same logical section.
  // - Start a NEW page only when the section type changes
  //   (e.g. Cover → Certification → Abstract → Chapter 1 → Chapter 2 → Conclusion...).
  // - Do NOT force a page break inside a long chapter that simply continues.
  // - This prevents the huge empty regions you saw.
  const MAJOR_SECTION_RE = /^(cover\s*page|certification|approval|declaration|dedication|acknowledgements?|abstract|table\s*of\s*contents|list\s*of\s*(figures|tables|abbreviations)|chapter\s*\d+|chapter\s+[ivxlcdm]+|conclusion|recommendations?|references?|bibliography|appendix|appendices)\b/i;

  function getSectionMeta(page) {
    const sectionTitle = String(page.dataset.sectionTitle || "").trim();
    const isToc = page.classList.contains("toc-page") || !!(page.querySelector(".toc-row, .toc-lines"));
    if (isToc) return { key: "__TOC__", title: "Table of Contents", isToc: true };

    const headingEl = page.querySelector("h1, h2, h3, .cover-title");
    const heading = (headingEl ? headingEl.textContent : "").replace(/\s+/g, " ").trim();
    const candidate = heading || sectionTitle || "";

    // Prefer the first major heading as the section identity
    if (MAJOR_SECTION_RE.test(candidate) && isExportPageHeading(candidate)) {
      // Normalize "Chapter 1: Introduction" → "chapter-1"
      const m = candidate.match(/^(chapter\s*\d+|chapter\s+[ivxlcdm]+|conclusion|recommendations?|references?|bibliography|appendix\s*[a-z0-9]*|cover|certification|declaration|dedication|acknowledgements?|abstract|table\s*of\s*contents|list\s*of\s*\w+)/i);
      const key = (m ? m[1] : candidate).toLowerCase().replace(/\s+/g, "-");
      return { key, title: candidate, isToc: false };
    }
    // Continuation of previous section
    return { key: sectionTitle || "continues", title: sectionTitle || heading, isToc: false };
  }

  // Split a single A4 page that contains several major prelim/end-matter headings
  // into virtual page pieces so each major unit can start on its own export page.
  function splitPageByMajorHeadings(page) {
    const content = page.querySelector(".a4-content") || page;
    const children = [...content.children];
    if (children.length < 2) return [page];
    const pieces = [];
    let bucket = [];
    let bucketTitle = "";
    const flush = () => {
      if (!bucket.length) return;
      const virtual = page.cloneNode(false);
      virtual.className = page.className;
      Object.keys(page.dataset || {}).forEach(k => { virtual.dataset[k] = page.dataset[k]; });
      if (bucketTitle) virtual.dataset.sectionTitle = bucketTitle;
      const wrap = document.createElement("div");
      wrap.className = "a4-content";
      bucket.forEach(n => wrap.appendChild(n.cloneNode(true)));
      virtual.appendChild(wrap);
      pieces.push(virtual);
      bucket = [];
    };
    children.forEach(child => {
      const tag = (child.tagName || "").toLowerCase();
      const text = (child.textContent || "").replace(/\s+/g, " ").trim();
      const isMajor = (tag === "h1" || tag === "h2" || tag === "h3") && isExportPageHeading(text);
      if (isMajor && bucket.length) {
        flush();
        bucketTitle = text;
      } else if (isMajor && !bucketTitle) {
        bucketTitle = text;
      }
      bucket.push(child);
    });
    flush();
    return pieces.length ? pieces : [page];
  }

  const groups = [];
  uniquePages.forEach(page => {
    const pieces = splitPageByMajorHeadings(page);
    pieces.forEach(piece => {
      const meta = getSectionMeta(piece);
      // Prefer dataset title from a split piece
      if (piece.dataset.sectionTitle && !meta.isToc) {
        meta.title = piece.dataset.sectionTitle;
        const m = meta.title.match(/^(chapter\s*\d+|chapter\s+[ivxlcdm]+|conclusion|recommendations?|references?|bibliography|appendix\s*[a-z0-9]*|cover|certification|declaration|dedication|acknowledgements?|abstract|table\s*of\s*contents|list\s*of\s*\w+)/i);
        if (m) meta.key = m[1].toLowerCase().replace(/\s+/g, "-");
      }
      const last = groups[groups.length - 1];
      if (last && last.key === meta.key) {
        last.pages.push(piece);
      } else {
        groups.push({ key: meta.key, title: meta.title, isToc: meta.isToc, pages: [piece] });
      }
    });
  });

  groups.forEach((group, gIdx) => {
    const section = document.createElement("section");
    section.className = "export-section";
    section.setAttribute("data-section", group.title || group.key);
    // Always start a new section on a new page (except the very first).
    if (gIdx > 0) {
      section.insertAdjacentHTML("beforeend", exportPageBreakHTML());
    }

    group.pages.forEach(page => {
      const content = page.querySelector(".a4-content") || page;
      const clone = content.cloneNode(true);
      // Remove any fixed/min heights that create huge empty regions in the export
      clone.style.minHeight = "auto";
      clone.style.height = "auto";
      clone.style.padding = "0";
      clone.style.margin = "0";
      clone.style.boxShadow = "none";
      clone.style.border = "none";
      clone.style.borderRadius = "0";
      clone.style.background = "transparent";

      // Strip editor UI
      clone.querySelectorAll(".tp-figure-handles, .tp-handle, .page-number, .a4-footer, .tp-image-placeholder, .document-stats").forEach(n => n.remove());
      clone.querySelectorAll(".tp-figure.selected").forEach(f => f.classList.remove("selected"));

      // TOC: replace flex rows with a proper 2-col table Word understands
      const tocHost = clone.querySelector(".toc-lines") || (clone.querySelector(".toc-row") ? clone : null);
      if (tocHost && tocHost.querySelector(".toc-row")) {
        const table = exportTocRowsAsTable(tocHost);
        if (table) {
          // Keep any heading before the rows
          const heading = clone.querySelector("h1, h2");
          tocHost.querySelectorAll(".toc-row").forEach(r => r.remove());
          // Remove empty leftover wrappers
          if (tocHost.classList.contains("toc-lines") || tocHost.querySelector(".toc-lines")) {
            const lines = tocHost.classList.contains("toc-lines") ? tocHost : tocHost.querySelector(".toc-lines");
            if (lines) lines.replaceWith(table);
            else tocHost.appendChild(table);
          } else {
            tocHost.appendChild(table);
          }
          // Ensure a TOC title exists
          if (!heading) {
            const h = document.createElement("h2");
            h.textContent = "TABLE OF CONTENTS";
            h.setAttribute("style", "text-align:left;font-weight:800;margin:0 0 12pt;");
            table.parentNode.insertBefore(h, table);
          }
        }
      }

      // Strip leftover markdown hashes from any text nodes / headings
      clone.querySelectorAll("h1,h2,h3,h4,p,span,div").forEach(el => {
        if (el.childNodes.length === 1 && el.childNodes[0].nodeType === 3) {
          el.textContent = el.textContent.replace(/^#+\s+/, "").replace(/^\*\*\s*|\s*\*\*$/g, "");
        }
      });

      // Strip any leftover editor chrome (handles, selection, placeholders)
      clone.querySelectorAll(".tp-figure-handles, .tp-handle, .page-number, .a4-footer, .tp-image-placeholder, .document-stats").forEach(n => n.remove());
      clone.querySelectorAll(".tp-figure.selected").forEach(f => f.classList.remove("selected"));

      clone.querySelectorAll("img").forEach(img => {
        const src = img.getAttribute("src");
        if (src) img.setAttribute("src", src);
        img.removeAttribute("width");
        img.removeAttribute("height");
        // Cap at half page width; block + auto margins = text above and below only (no side wrap)
        img.setAttribute("style", "max-width:48%;width:48%;height:auto;display:block;margin:12pt auto 8pt auto;page-break-inside:avoid;");
        img.setAttribute("width", "48%");
      });
      clone.querySelectorAll(".tp-figure").forEach(fig => {
        // Block figure, centered, ≤ half page — text flows top and bottom only
        fig.setAttribute("style", "text-align:center;margin:16pt auto 18pt auto;page-break-inside:avoid;display:block;width:48%;max-width:48%;float:none;clear:both;");
        fig.removeAttribute("width");
        const img = fig.querySelector("img");
        if (img) {
          img.setAttribute("style", "max-width:100%;width:100%;height:auto;display:block;margin:0 auto;page-break-inside:avoid;");
        }
        const cap = fig.querySelector(".fig-caption, .fig-main-label");
        if (cap) {
          cap.setAttribute("style", "display:block;text-align:center;font-size:10pt;font-weight:600;margin-top:6pt;margin-bottom:4pt;font-family:'Times New Roman',Times,serif;width:100%;");
        }
      });
      clone.querySelectorAll("table:not(.export-toc-table)").forEach(t => {
        t.setAttribute("style", "border-collapse:collapse;width:100%;margin:12pt 0;font-family:'Times New Roman',Times,serif;font-size:12pt;line-height:1.15;");
        t.querySelectorAll("th").forEach(cell => {
          cell.setAttribute("style", "border:1px solid #334155;padding:6pt 8pt;text-align:left;vertical-align:top;background:#f1f5f9;font-weight:700;");
        });
        t.querySelectorAll("td").forEach(cell => {
          cell.setAttribute("style", "border:1px solid #334155;padding:6pt 8pt;text-align:left;vertical-align:top;");
        });
      });
      // Apply the requested academic typography consistently in both exports.
      clone.querySelectorAll("p, li, td, th").forEach(el => {
        const prev = el.getAttribute("style") || "";
        el.setAttribute("style", (prev ? prev + ";" : "") + "font-family:'Times New Roman',Times,serif;font-size:12pt;line-height:1.15;");
      });
      clone.querySelectorAll("h1,h2,h3").forEach(el => {
        const prev = el.getAttribute("style") || "";
        el.setAttribute("style", (prev ? prev + ";" : "") + "font-family:'Times New Roman',Times,serif;");
      });

      section.appendChild(clone);
    });

    doc.appendChild(section);
  });

  collapseExportLayout(doc);
  const text = (doc.textContent || "").replace(/\s+/g, " ").trim();
  if (text.length < 40) {
    throw new Error("Export content looks empty. Open the merged paper on screen, then try Download again.");
  }
  return doc;
}

function chooseMonkeyScoutFooter(){
  return new Promise(resolve => {
    const existing = document.getElementById("monkeyScoutExportChoice");
    if (existing) existing.remove();
    const overlay = document.createElement("div");
    overlay.id = "monkeyScoutExportChoice";
    overlay.style.cssText = "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,.62);display:flex;align-items:center;justify-content:center;padding:18px;";
    overlay.innerHTML = `
      <div role="dialog" aria-modal="true" aria-labelledby="monkeyScoutChoiceTitle" style="width:min(420px,100%);background:#fff;color:#172033;border-radius:16px;padding:22px;box-shadow:0 24px 70px rgba(0,0,0,.28);font-family:Arial,sans-serif;">
        <h3 id="monkeyScoutChoiceTitle" style="margin:0 0 8px;font-size:18px;">Choose your document footer</h3>
        <p style="margin:0 0 18px;color:#64748b;font-size:13px;line-height:1.45;">Choose whether the document should display Monkey Scout on each page.</p>
        <button type="button" data-choice="with" style="display:block;width:100%;padding:13px 14px;border:1px solid #cbd5e1;border-radius:10px;background:#f8fafc;color:#172033;text-align:left;font-weight:700;margin-bottom:10px;cursor:pointer;">With Monkey Scout <span style="display:block;font-weight:400;font-size:12px;color:#64748b;margin-top:4px;">monkey scout on the left · page number on the right</span></button>
        <button type="button" data-choice="without" style="display:block;width:100%;padding:13px 14px;border:1px solid #cbd5e1;border-radius:10px;background:#fff;color:#172033;text-align:left;font-weight:700;cursor:pointer;">Without Monkey Scout <span style="display:block;font-weight:400;font-size:12px;color:#64748b;margin-top:4px;">page number only</span></button>
        <button type="button" data-choice="cancel" style="display:block;margin:12px 0 0 auto;padding:8px 12px;border:0;background:transparent;color:#64748b;cursor:pointer;">Cancel</button>
      </div>`;
    const finish = value => { overlay.remove(); resolve(value); };
    overlay.addEventListener("click", e => {
      if (e.target === overlay) return finish(null);
      const choice = e.target.closest("[data-choice]")?.dataset.choice;
      if (choice === "with") finish(true);
      else if (choice === "without") finish(false);
      else if (choice === "cancel") finish(null);
    });
    document.body.appendChild(overlay);
  });
}

async function downloadMergedAsPDF(includeMonkeyScout = false){
  const btn = document.getElementById("downloadMergedPdfBtn");
  if (!btn) return;
  const originalLabel = btn.innerHTML;
  btn.disabled = true;
  btn.textContent = "Preparing print preview…";

  const closePreview = () => {
    const old = document.getElementById("msPrintOverlay");
    if (old) {
      const frame = old.querySelector("iframe");
      if (frame && frame.dataset.blobUrl) {
        try { URL.revokeObjectURL(frame.dataset.blobUrl); } catch (_) {}
      }
      old.remove();
    }
  };

  try {
    const built = buildMergedExportDocument();
    const plainText = (built.textContent || "").replace(/\s+/g, " ").trim();
    if (plainText.length < 40) {
      throw new Error("The paper content is empty. Merge your paper before printing.");
    }

    built.querySelectorAll(".export-pagebreak").forEach(node => node.remove());
    const sections = [...built.querySelectorAll(":scope > .export-section")];
    if (!sections.length) {
      throw new Error("No formatted paper sections were found. Please merge the paper again.");
    }

    const roman = n => {
      const values = [[1000,"m"],[900,"cm"],[500,"d"],[400,"cd"],[100,"c"],[90,"xc"],[50,"l"],[40,"xl"],[10,"x"],[9,"ix"],[5,"v"],[4,"iv"],[1,"i"]];
      let result = "";
      for (const [value, symbol] of values) {
        while (n >= value) { result += symbol; n -= value; }
      }
      return result;
    };
    let preliminaryNo = 0, bodyNo = 0, bodyStarted = false, physicalPageCount = 0;

    sections.forEach((section) => {
      const sectionName = String(section.getAttribute("data-section") || "").replace(/\s+/g, " ").trim();
      const isChapterOne = /^chapter\s*(one|1|i)\b/i.test(sectionName);
      const isBodySection = /^(chapter\s*\d+|chapter\s+[ivxlcdm]+|conclusion|recommendations?|references?|bibliography|appendix|appendices)\b/i.test(sectionName);
      if (isChapterOne) bodyStarted = true;
      else if (isBodySection && !bodyStarted && /^chapter/i.test(sectionName)) bodyStarted = true;

      let pageNodes = [...section.querySelectorAll(":scope > .export-page")];
      // This dashboard's builder puts content directly in the section.
      // Treat the section itself as one flowing page so PDF still works.
      if (!pageNodes.length) pageNodes = [section];

      pageNodes.forEach((pageNode) => {
        physicalPageCount++;
        pageNode.classList.add("ms-print-page");
        pageNode.setAttribute("data-ms-page", String(physicalPageCount));
        pageNode.style.cssText = [
          "position:relative!important",
          "display:block!important",
          "box-sizing:border-box!important",
          "width:100%!important",
          "max-width:100%!important",
          "min-height:0!important",
          "height:auto!important",
          "margin:0!important",
          "padding:0!important",
          "overflow:visible!important",
          "background:#fff!important",
          "color:#000!important",
          "font-family:'Times New Roman',Times,serif!important",
          "font-size:12pt!important",
          "line-height:1.5!important"
        ].join(";");

        const content = pageNode.firstElementChild || pageNode;
        content.style.setProperty("font-family", "'Times New Roman',Times,serif", "important");
        content.style.setProperty("font-size", "12pt", "important");
        content.style.setProperty("line-height", "1.15", "important");
        content.style.setProperty("min-height", "auto", "important");
        content.style.setProperty("height", "auto", "important");
        content.querySelectorAll("p,li,td,th,div,span").forEach(el => {
          el.style.setProperty("font-family", "'Times New Roman',Times,serif", "important");
          el.style.setProperty("font-size", "12pt", "important");
          el.style.setProperty("line-height", "1.15", "important");
        });
        content.querySelectorAll("table").forEach(table => {
          table.style.setProperty("max-width", "100%", "important");
          table.style.setProperty("border-collapse", "collapse", "important");
        });
        content.querySelectorAll("img").forEach(img => {
          img.style.setProperty("max-width", "100%", "important");
          img.style.setProperty("height", "auto", "important");
        });

        const isCover = /^(cover(\s*page)?|title\s*page)\b/i.test(sectionName);
        let visibleNumber = "";
        if (!isCover) {
          if (!bodyStarted) {
            preliminaryNo++;
            visibleNumber = roman(preliminaryNo);
          } else {
            bodyNo++;
            visibleNumber = String(bodyNo);
          }
        }
        if (includeMonkeyScout && !built.querySelector(".ms-print-footer")) {
          const footer = document.createElement("div");
          footer.className = "ms-print-footer";
          footer.innerHTML = "<span>monkey scout</span><span></span>";
          built.appendChild(footer);
        }
      });
    });

    if (!physicalPageCount) throw new Error("No printable pages were found.");

    const amp = "&" + "amp;";
    const lt = "&" + "lt;";
    const gt = "&" + "gt;";
    const quot = "&" + "quot;";
    const title = String(getMergedExportTitle())
      .replace(/&/g, amp).replace(/</g, lt).replace(/>/g, gt).replace(/"/g, quot);

    const printCss = [
      "@page { size: A4 portrait; margin: 18mm 16mm 20mm; }",
      "html, body { margin:0!important; padding:0!important; background:#fff!important; }",
      "body { color:#111!important; font-family:'Times New Roman',Times,serif!important; font-size:12pt!important; line-height:1.55!important; -webkit-print-color-adjust:exact; print-color-adjust:exact; }",
      "*, *::before, *::after { box-sizing:border-box; }",
      ".export-section { display:block!important; margin:0!important; padding:0!important; }",
      ".export-section:not(:first-child) { break-before:page; page-break-before:always; }",
      ".export-pagebreak, .page-number, .a4-footer, .document-stats, .tp-figure-handles, .tp-handle, .workflow-editor, .workflow-output-actions { display:none!important; }",
      ".ms-print-page { position:relative!important; background:#fff!important; width:auto!important; min-height:0!important; height:auto!important; padding:0!important; margin:0!important; }",
      "p { margin:0 0 10pt; text-align:justify; orphans:2; widows:2; }",
      "li, ol, ul { margin:0 0 4pt; page-break-inside:auto; break-inside:auto; }",
      "h1 { font-size:18pt; font-weight:700; letter-spacing:-0.01em; margin:0 0 12pt; color:#0a0a0a; border-bottom:1.5pt solid #1a1a1a; padding-bottom:6pt; }",
      "h2 { font-size:14pt; font-weight:700; margin:16pt 0 8pt; color:#111; }",
      "h3 { font-size:12.5pt; font-weight:700; margin:12pt 0 6pt; color:#222; }",
      "h1, h2, h3, h4 { break-after:avoid; page-break-after:avoid; page-break-inside:auto; break-inside:auto; }",
      ".ms-print-page h1,.ms-print-page h2,.ms-print-page h3,.ms-print-page h4 { font-family:'Times New Roman',Times,serif!important; break-after:avoid; page-break-after:avoid; }",
      ".ms-print-page p,.ms-print-page li,.ms-print-page td,.ms-print-page th { font-family:'Times New Roman',Times,serif!important; font-size:12pt!important; line-height:1.55!important; }",
      ".ms-print-page table { max-width:100%!important; margin:10pt 0; border-collapse:collapse; }",
      ".ms-print-page th, .ms-print-page td { border:0.5pt solid #bbb; padding:5pt 7pt; }",
      ".ms-print-page th { background:#f3f4f6; font-weight:700; }",
      ".ms-print-page img, img { max-width:70%!important; height:auto!important; display:block; margin:10pt auto; }",
      ".tp-figure { display:block; width:70%; max-width:70%; margin:12pt auto; text-align:center; }",
      ".fig-label, .fig-caption { font-size:10pt; color:#333; margin-top:4pt; }",
      ".ms-print-footer { position:fixed; left:16mm; right:16mm; bottom:8mm; display:flex; justify-content:space-between; font:9pt 'Times New Roman',Times,serif; color:#555; border-top:0.5pt solid #ddd; padding-top:4pt; }",
      ".ms-print-bar { position:sticky; top:0; z-index:5; display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 16px; background:linear-gradient(135deg,#0a4a35 0%,#073f2d 55%,#052e22 100%); color:#fff; box-shadow:0 4px 18px rgba(0,0,0,.18); font-family:Inter,system-ui,Arial,sans-serif; }",
      ".ms-print-bar .ms-print-title { font-size:13px; font-weight:700; letter-spacing:0.02em; opacity:.95; }",
      ".ms-print-bar button { border:0; border-radius:9px; padding:10px 16px; font-weight:700; font-size:13px; cursor:pointer; transition:transform .12s ease, box-shadow .12s ease, background .12s ease, color .12s ease; }",
      ".ms-print-bar .go { background:#fff; color:#073f2d; box-shadow:0 2px 8px rgba(0,0,0,.12); }",
      ".ms-print-bar .go:hover { background:#f0fdf4; color:#052e22; transform:translateY(-1px); box-shadow:0 4px 12px rgba(0,0,0,.16); }",
      ".ms-print-bar .go:active { background:#fff; color:#052e22; transform:translateY(0); }",
      "@media print { .ms-print-bar { display:none!important; } html, body { background:#fff!important; } }",
      "@media screen {",
      "  html, body { background:linear-gradient(180deg,#0f2920 0%,#1a3d32 40%,#e8ece9 40%,#e8ece9 100%)!important; min-height:100%; }",
      "  body { padding:0 0 40px; }",
      "  .export-section {",
      "    background:#fff; margin:20px auto; max-width:210mm; padding:18mm 16mm;",
      "    box-shadow:0 12px 40px rgba(0,0,0,.18), 0 2px 8px rgba(0,0,0,.08);",
      "    border-radius:2px; border:1px solid rgba(0,0,0,.06);",
      "  }",
      "  .export-section:first-of-type { margin-top:18px; }",
      "}"
    ].join("\n");

    // Outer overlay already provides the single Print / Save as PDF control.
    // Do not inject a second button inside the iframe document.
    const printHtml = "<!doctype html><html><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>" + title + "</title><style>" + printCss + "</style></head><body>" +
      built.innerHTML + "</body></html>";

    const blob = new Blob([printHtml], { type: "text/html" });
    const blobUrl = URL.createObjectURL(blob);

    closePreview();
    const overlay = document.createElement("div");
    overlay.id = "msPrintOverlay";
    overlay.style.cssText = "position:fixed;inset:0;z-index:2147483646;background:#0b1f18;display:flex;flex-direction:column;";
    overlay.innerHTML =
      "<div style=\"display:flex;gap:10px;align-items:center;justify-content:space-between;padding:12px 16px;background:linear-gradient(135deg,#0a4a35 0%,#073f2d 55%,#052e22 100%);color:#fff;font-family:Inter,system-ui,Arial,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.22);\">" +
        "<div style=\"display:flex;align-items:center;gap:10px\">" +
          "<span style=\"width:10px;height:10px;border-radius:50%;background:#34d399;box-shadow:0 0 0 3px rgba(52,211,153,.25)\"></span>" +
          "<strong style=\"font-size:14px;letter-spacing:0.01em\">Print preview</strong>" +
        "</div>" +
        "<div style=\"display:flex;gap:8px\">" +
          "<button type=\"button\" data-print style=\"border:0;border-radius:9px;padding:10px 16px;font-weight:700;font-size:13px;background:#fff;color:#073f2d;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.12)\">Print / Save as PDF</button>" +
          "<button type=\"button\" data-close style=\"border:1px solid rgba(255,255,255,.28);border-radius:9px;padding:10px 14px;font-weight:600;font-size:13px;background:transparent;color:#fff;cursor:pointer\">Close</button>" +
        "</div>" +
      "</div>" +
      "<iframe title=\"Monkey Scout print preview\" style=\"flex:1;width:100%;border:0;background:#e8ece9\"></iframe>";
    document.body.appendChild(overlay);
    const frame = overlay.querySelector("iframe");
    frame.dataset.blobUrl = blobUrl;
    frame.src = blobUrl;

    overlay.querySelector("[data-close]").onclick = closePreview;
    overlay.querySelector("[data-print]").onclick = () => {
      try {
        const win = frame.contentWindow;
        if (win && typeof win.print === "function") {
          win.focus();
          win.print();
          return;
        }
      } catch (_) {}
      // Direct navigation fallback if the phone blocks iframe printing.
      window.location.href = blobUrl;
    };
  } catch (err) {
    console.error("Monkey Scout print export failed:", err);
    closePreview();
    alert("Could not open print preview: " + (err && err.message ? err.message : "Unknown error"));
  } finally {
    btn.disabled = false;
    btn.innerHTML = originalLabel;
  }
}

async function downloadMergedAsDocx(includeMonkeyScout = false){
  const btn = document.getElementById("downloadMergedDocxBtn");
  if (!btn) return;
  if (!window.docx || !window.docxHtml || !window.docxHtml.htmlToContent || typeof saveAs === "undefined") {
    alert("The Word export library did not load. Check your internet connection and refresh the page.");
    return;
  }
  const originalLabel = btn.innerHTML;
  btn.disabled = true;
  btn.textContent = "Preparing Word…";
  try {
    const root = buildMergedExportDocument();
    collapseExportLayout(root);
    // Prefer logical export-sections (one major academic unit each).
    let sections = [...root.querySelectorAll(":scope > .export-section")];
    if (!sections.length) sections = [root];

    // Further split any section that still contains multiple major prelim/end-matter
    // headings so each starts on its own Word page (Certification, Abstract, etc.).
    // A bare "Appendices" title is not a split, so it cannot print as an empty page.
    const expanded = [];
    sections.forEach(sec => {
      const host = document.createElement("div");
      host.innerHTML = sec.innerHTML;
      const blocks = [...host.childNodes].filter(n => n.nodeType === 1 || (n.nodeType === 3 && String(n.textContent || "").trim()));
      if (blocks.length < 2) {
        expanded.push(sec);
        return;
      }
      let current = document.createElement("section");
      current.className = "export-section";
      current.setAttribute("data-section", sec.getAttribute("data-section") || "");
      let started = false;
      let pieceCount = 0;
      const flush = () => {
        if (!current.childNodes.length) return;
        const pieceText = (current.textContent || "").replace(/\s+/g, " ").trim();
        if (!pieceText) {
          current = document.createElement("section");
          current.className = "export-section";
          return;
        }
        expanded.push(current);
        pieceCount++;
        current = document.createElement("section");
        current.className = "export-section";
      };
      blocks.forEach(node => {
        if (node.nodeType !== 1) {
          current.appendChild(node.cloneNode(true));
          return;
        }
        if (node.classList && node.classList.contains("export-pagebreak")) return;
        const tag = (node.tagName || "").toLowerCase();
        const text = (node.textContent || "").replace(/\s+/g, " ").trim();
        const isMajorHeading = (tag === "h1" || tag === "h2" || tag === "h3") && isExportPageHeading(text);
        if (isMajorHeading && started && (current.textContent || "").replace(/\s+/g, " ").trim()) {
          flush();
          current.setAttribute("data-section", text);
        }
        if (isMajorHeading && !current.getAttribute("data-section")) {
          current.setAttribute("data-section", text);
        }
        current.appendChild(node.cloneNode(true));
        started = true;
      });
      flush();
      if (!pieceCount) expanded.push(sec);
    });
    sections = expanded.length ? expanded : sections;

    const plainProbe = (root.textContent || "").replace(/\s+/g, " ").trim();
    if (plainProbe.length < 40) throw new Error("Word export content is empty. Generate and merge your sections, then try again.");

    // Convert remote images to data URLs so the DOCX embeds real image bytes.
    const toDataUrl = blob => new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = () => resolve(String(reader.result || ""));
      reader.onerror = reject;
      reader.readAsDataURL(blob);
    });
    for (const img of root.querySelectorAll("img")) {
      const src = img.getAttribute("src") || "";
      if (!src || src.startsWith("data:")) continue;
      try {
        const response = await fetch(src, { mode: "cors", credentials: "omit" });
        if (!response.ok) throw new Error("Image request failed");
        img.setAttribute("src", await toDataUrl(await response.blob()));
      } catch (imageError) {
        console.warn("A figure could not be embedded in the Word file:", src, imageError);
        const alt = img.getAttribute("alt") || "Figure image unavailable during export";
        img.replaceWith(document.createTextNode("[" + alt + "]"));
      }
    }
    // Also convert images inside expanded section clones
    for (const sec of sections) {
      for (const img of sec.querySelectorAll("img")) {
        const src = img.getAttribute("src") || "";
        if (!src || src.startsWith("data:")) continue;
        try {
          const response = await fetch(src, { mode: "cors", credentials: "omit" });
          if (!response.ok) throw new Error("Image request failed");
          img.setAttribute("src", await toDataUrl(await response.blob()));
        } catch (_) {
          const alt = img.getAttribute("alt") || "Figure";
          img.replaceWith(document.createTextNode("[" + alt + "]"));
        }
      }
    }

    const css = `
      body { font-family: "Times New Roman"; font-size: 12pt; color: #1e293b; line-height: 1.15; }
      p, li, td, th, div { font-family: "Times New Roman"; font-size: 12pt; line-height: 1.15; }
      p { margin-top: 0; margin-bottom: 8pt; text-align: justify; line-height: 1.15; }
      h1 { font-family: "Times New Roman"; font-size: 16pt; font-weight: bold; text-align: center; margin-top: 18pt; margin-bottom: 12pt; }
      h2 { font-family: "Times New Roman"; font-size: 14pt; font-weight: bold; margin-top: 14pt; margin-bottom: 8pt; }
      h3 { font-family: "Times New Roman"; font-size: 12pt; font-weight: bold; margin-top: 12pt; margin-bottom: 6pt; }
      table { border-collapse: collapse; width: 100%; margin-top: 8pt; margin-bottom: 8pt; }
      th, td { border: 1px solid #334155; padding: 5pt 6pt; vertical-align: top; }
      .export-toc-table td { border: none !important; }
      img { max-width: 48%; height: auto; display: block; margin: 12pt auto 8pt auto; }
      .tp-figure { display: block; width: 48%; max-width: 48%; margin: 16pt auto 18pt auto; text-align: center; float: none; clear: both; page-break-inside: avoid; }
      .tp-figure img { max-width: 100%; width: 100%; height: auto; display: block; margin: 0 auto; }
      .fig-caption, .fig-main-label { display: block; text-align: center; font-size: 10pt; font-weight: 600; margin-top: 6pt; }
    `;

    // Classify each logical section for academic page numbering.
    const classifySection = (sec) => {
      const title = String(sec.getAttribute("data-section") || "").trim();
      const heading = ((sec.querySelector("h1,h2,h3") || {}).textContent || "").replace(/\s+/g, " ").trim();
      const probe = (title || heading || (sec.textContent || "").slice(0, 80)).toLowerCase();
      const hasToc = !!(sec.querySelector(".export-toc-table, .toc-row, .toc-lines"));
      if (hasToc || /table\s*of\s*contents|^contents$/.test(probe)) return "toc";
      if (/^cover|title\s*page/.test(probe) || sec.classList.contains("cover-page")) return "cover";
      if (/certification|approval|declaration|dedication|acknowledgements?|abstract|list of (tables|figures|abbreviations|symbols)|preface|foreword/.test(probe)) return "prelim";
      if (/^chapter\s|conclusions?|recommendations?|references?|bibliography|appendices|appendix/.test(probe)) return "body";
      // Fallback: early untitled blocks before any body heading → prelim
      return "body";
    };

    const coverSecs = [];
    const prelimSecs = [];
    const bodySecs = [];
    let seenBody = false;
    sections.forEach(sec => {
      // Strip leftover pagebreak markers; we inject real Word page breaks ourselves.
      sec.querySelectorAll(".export-pagebreak").forEach(n => n.remove());
      const kind = classifySection(sec);
      if (kind === "cover" && !coverSecs.length && !seenBody) {
        coverSecs.push(sec);
      } else if ((kind === "prelim" || kind === "toc") && !seenBody) {
        prelimSecs.push(sec);
      } else if (kind === "cover" && !seenBody) {
        // Extra cover-like block still before body
        prelimSecs.push(sec);
      } else {
        seenBody = true;
        bodySecs.push(sec);
      }
    });
    if (!coverSecs.length && sections.length) {
      // Treat first section as cover when nothing matched.
      const first = sections[0];
      if (!prelimSecs.includes(first) && !bodySecs.includes(first)) coverSecs.push(first);
      else if (prelimSecs[0] === first) {
        // keep as is
      } else if (bodySecs[0] === first) {
        bodySecs.shift();
        coverSecs.push(first);
      }
    }

    const pageBreakPara = () => new docx.Paragraph({
      children: [new docx.PageBreak()]
    });

    const sectionToChildren = (secList) => {
      const out = [];
      secList.forEach((sec, idx) => {
        // Clean clone for conversion
        const wrapper = document.createElement("div");
        const clean = sec.cloneNode(true);
        clean.querySelectorAll(".export-pagebreak, .tp-figure-handles, .tp-handle, .page-number, .a4-footer, .document-stats").forEach(n => n.remove());
        wrapper.appendChild(clean);
        let converted = [];
        try {
          converted = docxHtml.htmlToContent(wrapper.innerHTML, {
            stylesheet: css,
            maxImageWidth: 280,
            onWarning: warning => console.warn("Word conversion note:", warning)
          }) || [];
        } catch (convErr) {
          console.warn("Section conversion failed:", convErr);
          converted = [new docx.Paragraph({
            children: [new docx.TextRun({ text: (sec.textContent || "").replace(/\s+/g, " ").trim().slice(0, 5000), font: "Times New Roman", size: 24 })]
          })];
        }
        if (!converted.length) return;
        const visible = (sec.textContent || "").replace(/\s+/g, " ").trim();
        if (!visible) return;
        if (out.length) out.push(pageBreakPara());
        out.push(...converted);
      });
      return out;
    };

    const coverChildren = sectionToChildren(coverSecs);
    const prelimChildren = sectionToChildren(prelimSecs);
    const bodyChildren = sectionToChildren(bodySecs);

    if (!coverChildren.length && !prelimChildren.length && !bodyChildren.length) {
      throw new Error("The Word converter could not read the paper content.");
    }

    const makeFooter = (showNumber = true) => new docx.Footer({
      children: [new docx.Paragraph({
        alignment: docx.AlignmentType.CENTER,
        border: { top: { style: docx.BorderStyle.SINGLE, size: 6, color: "CCCCCC", space: 8 } },
        spacing: { before: 120, after: 0, line: 276, lineRule: "auto" },
        children: [
          ...(includeMonkeyScout
            ? [new docx.TextRun({ text: "monkey scout", font: "Times New Roman", size: 16, color: "666666" }),
               new docx.TextRun({ text: "     ·     ", font: "Times New Roman", size: 16, color: "999999" })]
            : []),
          ...(showNumber ? [
            new docx.TextRun({ text: "Page ", font: "Times New Roman", size: 16, color: "555555" }),
            new docx.TextRun({ children: [docx.PageNumber.CURRENT], font: "Times New Roman", size: 16, color: "555555" })
          ] : [])
        ]
      })]
    });

    // A4: 11906 x 16838 twips; ~1 inch margins
    const pageSize = {
      size: { width: 11906, height: 16838 },
      margin: { top: 1440, right: 1440, bottom: 1440, left: 1440, footer: 720 }
    };

    // 1.15 line spacing ≈ 276 twips (240 = single)
    const LINE_115 = 276;

    const docxSections = [];
    if (coverChildren.length) {
      docxSections.push({
        properties: { page: pageSize },
        footers: { default: makeFooter(false) },
        children: coverChildren
      });
    }
    if (prelimChildren.length) {
      docxSections.push({
        properties: {
          page: {
            ...pageSize,
            pageNumbers: { start: 1, formatType: (docx.NumberFormat && docx.NumberFormat.LOWER_ROMAN) || "lowerRoman" }
          }
        },
        footers: { default: makeFooter(true) },
        children: prelimChildren
      });
    }
    if (bodyChildren.length) {
      docxSections.push({
        properties: {
          page: {
            ...pageSize,
            pageNumbers: { start: 1, formatType: (docx.NumberFormat && docx.NumberFormat.DECIMAL) || "decimal" }
          }
        },
        footers: { default: makeFooter(true) },
        children: bodyChildren
      });
    }

    // NOTE: must not be named `document` — that shadows the global DOM document
    // and triggers "Cannot access 'document' before initialization".
    const wordDoc = new docx.Document({
      creator: "Monkey Scout",
      title: getMergedExportTitle().replace(/_/g, " "),
      description: "Academic document exported from Monkey Scout",
      styles: {
        default: {
          document: {
            run: { font: "Times New Roman", size: 24 },
            paragraph: { spacing: { line: LINE_115, lineRule: "auto", after: 120 } }
          }
        },
        paragraphStyles: [
          {
            id: "Heading1",
            name: "Heading 1",
            basedOn: "Normal",
            next: "Normal",
            quickFormat: true,
            run: { font: "Times New Roman", size: 32, bold: true },
            paragraph: { spacing: { before: 240, after: 200, line: LINE_115, lineRule: "auto" }, alignment: "center" }
          },
          {
            id: "Heading2",
            name: "Heading 2",
            basedOn: "Normal",
            next: "Normal",
            quickFormat: true,
            run: { font: "Times New Roman", size: 28, bold: true },
            paragraph: { spacing: { before: 240, after: 160, line: LINE_115, lineRule: "auto" } }
          },
          {
            id: "Heading3",
            name: "Heading 3",
            basedOn: "Normal",
            next: "Normal",
            quickFormat: true,
            run: { font: "Times New Roman", size: 24, bold: true },
            paragraph: { spacing: { before: 200, after: 120, line: LINE_115, lineRule: "auto" } }
          }
        ]
      },
      sections: docxSections
    });

    const blob = await docx.Packer.toBlob(wordDoc);
    if (!blob || blob.size < 1000) throw new Error("The Word file was not generated correctly.");
    saveAs(blob, getMergedExportTitle() + ".docx");
  } catch (err) {
    console.error(err);
    alert("Could not generate Word file: " + (err.message || "Unknown error"));
  } finally {
    btn.disabled = false;
    btn.innerHTML = originalLabel;
  }
}


/* ========== IMAGE / FIGURE SUPPORT ========== */
let activeImagePanel = null;
let figureCounterByChapter = {};

function getChapterNumberFromTitle(title) {
  const t = String(title || "");
  const m = t.match(/chapter\s+(\d+|i{1,3}|iv|v|vi{0,3}|ix|x|one|two|three|four|five|six|seven|eight|nine|ten)/i);
  if (!m) return 0;
  const token = m[1].toLowerCase();
  const words = {one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10};
  const roman = {i:1,ii:2,iii:3,iv:4,v:5,vi:6,vii:7,viii:8,ix:9,x:10};
  if (/^\d+$/.test(token)) return parseInt(token, 10);
  return words[token] || roman[token] || 0;
}

function nextFigureLabel(container) {
  const title = container.dataset.title || "";
  const chap = getChapterNumberFromTitle(title) || Number(container.dataset.orderNo || 1) || 1;
  const key = String(chap);
  if (!figureCounterByChapter[key]) {
    const existing = (container.dataset.raw || "").match(/Fig\.?\s*\d+\.\d+/gi) || [];
    const nums = existing.map(s => {
      const mm = s.match(/(\d+)\.(\d+)/);
      return mm ? parseInt(mm[2], 10) : 0;
    });
    figureCounterByChapter[key] = (nums.length ? Math.max(...nums) : 0) + 1;
  }
  const idx = figureCounterByChapter[key]++;
  return { label: `Fig. ${chap}.${idx}`, chapter: chap, index: idx };
}

function buildFigureHTML(url, label, caption, widthPct = 70, mainLabel = "", autoGenerated = false) {
  const safeUrl = escapeHTML(url);
  const safeLabel = escapeHTML(label);
  const safeCap = escapeHTML(caption || "");
  const safeCaptionMeta = escapeHTML(caption || "");
  const safeMain = escapeHTML(mainLabel || "");
  const figureId = "figure-" + String(label || "figure").toLowerCase().replace(/[^a-z0-9]+/g, "-") + "-" + Date.now().toString(36);
  const w = Math.max(20, Math.min(100, Number(widthPct) || 70));
  return `<div class="tp-figure${autoGenerated ? " tp-ai-image" : ""}" data-fig-id="${figureId}" data-fig-label="${safeLabel}" data-fig-caption="${safeCaptionMeta}" data-fig-main-label="${safeMain}" data-fig-url="${safeUrl}" data-fig-width="${w}"${autoGenerated ? ' data-auto-image="1"' : ""} style="width:${w}%;max-width:100%;margin-left:auto;margin-right:auto">
  ${safeMain ? `<span class="fig-main-label">${safeMain}</span>` : ""}
  <img src="${safeUrl}" alt="${safeMain || safeLabel}" loading="lazy" draggable="false" />
  <span class="fig-caption"><span class="fig-label">${safeLabel}</span>${safeCap ? ": " + safeCap : ""}</span>
  <div class="tp-figure-handles">
    <div class="tp-handle move" title="Drag to move (including to another page)"></div>
    <div class="tp-handle resize" title="Resize (keep aspect ratio)"></div>
    <div class="tp-handle delete" title="Delete">×</div>
  </div>
</div>`;
}

/** Rebuild dataset.raw from the live DOM so moved/resized figures are kept. */
function syncSectionRawFromDOM(container) {
  // Never convert the Table of Contents into RICH_HTML — it must stay plain lines.
  if (container && container.dataset && container.dataset.kind === "toc") {
    return expandJammedTocText(container.dataset.raw || "");
  }
  const pages = container.querySelectorAll(".a4-content");
  if (!pages.length) return container.dataset.raw || "";
  pages.forEach(p => {
    p.querySelectorAll(".tp-figure").forEach(fig => {
      const styleW = (fig.style && fig.style.width) || "";
      const m = styleW.match(/([\d.]+)%/);
      if (m) fig.setAttribute("data-fig-width", String(Math.round(parseFloat(m[1]))));
      fig.classList.remove("selected");
      // Strip UI handles from saved HTML; they are re-injected on bind
      const handles = fig.querySelector(".tp-figure-handles");
      if (handles) handles.remove();
      delete fig.dataset.bound;
    });
  });
  const parts = [];
  pages.forEach(p => { parts.push(p.innerHTML); });
  const html = parts.join("\n");
  container.dataset.raw = "[[TEMPAPER_RICH_HTML]]" + html;
  // Re-inject handles for live UI after serializing
  container.querySelectorAll(".tp-figure").forEach(fig => { delete fig.dataset.bound; });
  bindFigureInteractions(container);
  return container.dataset.raw;
}

function extractFiguresFromHTML(html) {
  const tmp = document.createElement("div");
  tmp.innerHTML = html.startsWith("[[TEMPAPER_RICH_HTML]]") ? html.slice("[[TEMPAPER_RICH_HTML]]".length) : html;
  return [...tmp.querySelectorAll(".tp-figure")].map(fig => ({
    id: fig.dataset.figId || "",
    label: fig.dataset.figLabel || "",
    url: fig.dataset.figUrl || (fig.querySelector("img") && fig.querySelector("img").src) || "",
    caption: (fig.querySelector(".fig-caption")?.textContent || "").replace(/^Fig\.?\s*\d+\.\d+\s*:?\s*/i, "").trim(),
    outer: fig.outerHTML
  }));
}

function showImagePanel(container, targetPlaceholder = null, preselectedFile = null) {
  document.querySelectorAll(".tp-image-panel").forEach(p => p.remove());
  const placeholderMain = targetPlaceholder ? (targetPlaceholder.dataset.figMainLabel || "") : "";
  const placeholderSub = targetPlaceholder ? (targetPlaceholder.dataset.figCaption || "") : "";
  const panel = document.createElement("div");
  panel.className = "tp-image-panel show";

  // Build previous-images strip from local + session library
  let prevHtml = "";
  try {
    const uidLib = getWorkflowUserId() || localStorage.getItem("user_id") || "guest";
    const prev = JSON.parse(localStorage.getItem("ms_image_library_" + uidLib) || "[]");
    if (prev.length) {
      prevHtml = `<div style="margin:8px 0 4px;font-size:12px;font-weight:700;color:var(--text)">Previous images</div>
        <div style="display:flex;gap:8px;overflow-x:auto;padding:4px 0 8px;">` +
        prev.slice(0, 16).map((img, i) => {
          const src = String(img.display_url || img.url || "").replace(/"/g, "");
          return `<button type="button" data-prev-img="${i}" title="Reuse this image" style="flex:0 0 auto;width:64px;height:64px;border-radius:8px;border:1px solid var(--border);padding:0;overflow:hidden;cursor:pointer;background:#111;">
            <img src="${src}" alt="" style="width:100%;height:100%;object-fit:cover;display:block;pointer-events:none"/>
          </button>`;
        }).join("") + `</div>`;
    }
  } catch (_) {}

  panel.innerHTML = `
    <h4>${targetPlaceholder ? "Fill this illustration position" : "Add Image to this section"}</h4>
    <div class="hint">Choose from your device, or pick a previous image from your library. The figure is saved with its academic label and caption.</div>
    ${placeholderMain ? `<div class="image-target-label"><strong>${escapeHTML(placeholderMain)}</strong></div>` : ""}
    ${prevHtml}
    <div class="dropzone" id="tpDropZone" tabindex="0" role="button" aria-label="Drop image here or click to choose">
      <div class="dz-icon">⬆</div>
      <div class="dz-title">From device — drag & drop or click</div>
      <div class="dz-sub">JPG, PNG, GIF, WebP · max 8 MB</div>
      <input type="file" accept="image/*" id="tpImageFile" hidden />
    </div>
    <div class="preview-box" id="tpImagePreview"><span style="color:var(--muted);font-size:13px">No image selected</span></div>
    <div class="row">
      <input type="text" id="tpImageCaption" value="${escapeHTML(placeholderSub)}" placeholder="Caption / sub-label (e.g. Background of coding diagram)" />
    </div>
    <div class="actions">
      <button type="button" data-cancel>Cancel</button>
      <button type="button" class="primary" data-upload>Upload & Insert</button>
      <button type="button" class="primary" data-insert-prev style="display:none">Insert selected image</button>
    </div>
    <div class="status" id="tpImageStatus"></div>
  `;
  container.appendChild(panel);
  activeImagePanel = panel;

  // Reuse previous image without re-upload
  let selectedPrevUrl = "";
  panel.querySelectorAll("[data-prev-img]").forEach(btn => {
    btn.addEventListener("click", () => {
      try {
        const uidLib = getWorkflowUserId() || localStorage.getItem("user_id") || "guest";
        const prev = JSON.parse(localStorage.getItem("ms_image_library_" + uidLib) || "[]");
        const img = prev[Number(btn.dataset.prevImg)];
        if (!img) return;
        selectedPrevUrl = img.display_url || img.url;
        const preview = panel.querySelector("#tpImagePreview");
        if (preview) preview.innerHTML = `<img src="${selectedPrevUrl}" alt="preview" style="max-width:100%;max-height:160px;border-radius:8px"/>`;
        const up = panel.querySelector("[data-upload]");
        const ins = panel.querySelector("[data-insert-prev]");
        if (up) up.style.display = "none";
        if (ins) ins.style.display = "";
        panel.querySelectorAll("[data-prev-img]").forEach(b => b.style.outline = "");
        btn.style.outline = "2px solid #0c8b5a";
      } catch (_) {}
    });
  });
  const insertPrevBtn = panel.querySelector("[data-insert-prev]");
  if (insertPrevBtn) {
    insertPrevBtn.onclick = () => {
      if (!selectedPrevUrl) return;
      const caption = (panel.querySelector("#tpImageCaption")?.value || "").trim();
      const { label } = nextFigureLabel(container);
      const mainLabel = placeholderMain;
      const figHtml = buildFigureHTML(selectedPrevUrl, label, caption, 70, mainLabel, !!targetPlaceholder);
      let baseHtml;
      const currentRaw = container.dataset.raw || "";
      if (currentRaw.startsWith("[[TEMPAPER_RICH_HTML]]")) {
        baseHtml = currentRaw.slice("[[TEMPAPER_RICH_HTML]]".length);
      } else {
        baseHtml = markdownToHTML(cleanPaperText(currentRaw));
      }
      let nextHtml = baseHtml;
      if (targetPlaceholder) {
        const temp = document.createElement("div");
        temp.innerHTML = baseHtml;
        const target = [...temp.querySelectorAll(".tp-image-placeholder")].find(node => node.dataset.placeholderId === targetPlaceholder.dataset.placeholderId);
        if (target) {
          const figureNode = document.createElement("div");
          figureNode.innerHTML = figHtml;
          target.replaceWith(figureNode.firstElementChild);
          nextHtml = temp.innerHTML;
        } else {
          nextHtml = baseHtml + figHtml;
        }
      } else {
        nextHtml = baseHtml + figHtml;
      }
      const rich = "[[TEMPAPER_RICH_HTML]]" + nextHtml;
      container.dataset.raw = rich;
      rerenderWorkflowSection(container, rich, { title: container.dataset.title, kind: container.dataset.kind });
      panel.remove();
      activeImagePanel = null;
      try { refreshListOfFigures(); } catch (_) {}
    };
  }

  // Inject dropzone styles once
  if (!document.getElementById("tp-dropzone-css")) {
    const st = document.createElement("style");
    st.id = "tp-dropzone-css";
    st.textContent = `
      .tp-image-panel .dropzone{
        border:1.5px dashed rgba(129,140,248,0.45);
        border-radius:12px;
        padding:18px 14px;
        text-align:center;
        cursor:pointer;
        background:rgba(99,102,241,0.06);
        transition:border-color .15s, background .15s, transform .15s;
        margin:10px 0 12px;
        user-select:none;
      }
      .tp-image-panel .dropzone:hover, .tp-image-panel .dropzone:focus{
        border-color:rgba(129,140,248,0.85);
        background:rgba(99,102,241,0.12);
      }
      .tp-image-panel .dropzone.dragover{
        border-color:#818cf8;
        background:rgba(99,102,241,0.18);
        transform:scale(1.01);
      }
      .tp-image-panel .dz-icon{font-size:22px;margin-bottom:6px;opacity:.85}
      .tp-image-panel .dz-title{font-size:13.5px;font-weight:650;color:var(--text)}
      .tp-image-panel .dz-sub{font-size:11.5px;color:var(--muted);margin-top:4px}
      .tp-image-panel .preview-box img{max-height:160px;max-width:100%;object-fit:contain;border-radius:8px}
    `;
    document.head.appendChild(st);
  }

  const fileInput = panel.querySelector("#tpImageFile");
  const dropZone = panel.querySelector("#tpDropZone");
  const preview = panel.querySelector("#tpImagePreview");
  const status = panel.querySelector("#tpImageStatus");
  let selectedFile = null;
  let objectUrl = null;

  const acceptFile = (f) => {
    if (!f) return;
    if (!/^image\//i.test(f.type) && !/\.(jpe?g|png|gif|webp|bmp)$/i.test(f.name || "")) {
      status.textContent = "Please choose an image file (JPG, PNG, GIF, WebP).";
      status.className = "status error";
      return;
    }
    if (f.size > 8 * 1024 * 1024) {
      status.textContent = "Image must be under 8 MB.";
      status.className = "status error";
      return;
    }
    selectedFile = f;
    if (objectUrl) URL.revokeObjectURL(objectUrl);
    objectUrl = URL.createObjectURL(f);
    preview.innerHTML = `<img src="${objectUrl}" alt="preview" />`;
    status.textContent = f.name || "Image selected";
    status.className = "status success";
    const title = dropZone.querySelector(".dz-title");
    if (title) title.textContent = "Image ready — add a caption and upload";
  };

  dropZone.addEventListener("click", () => fileInput.click());
  dropZone.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fileInput.click(); }
  });
  fileInput.addEventListener("change", () => {
    const f = fileInput.files && fileInput.files[0];
    acceptFile(f);
  });

  ["dragenter","dragover"].forEach(ev => {
    dropZone.addEventListener(ev, (e) => {
      e.preventDefault(); e.stopPropagation();
      dropZone.classList.add("dragover");
    });
  });
  ["dragleave","dragend"].forEach(ev => {
    dropZone.addEventListener(ev, (e) => {
      e.preventDefault(); e.stopPropagation();
      dropZone.classList.remove("dragover");
    });
  });
  dropZone.addEventListener("drop", (e) => {
    e.preventDefault(); e.stopPropagation();
    dropZone.classList.remove("dragover");
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    acceptFile(f);
  });


  // Paste image from clipboard into dropzone
  panel.addEventListener("paste", (e) => {
    const items = e.clipboardData && e.clipboardData.items;
    if (!items) return;
    for (const it of items) {
      if (it.type && it.type.startsWith("image/")) {
        e.preventDefault();
        const f = it.getAsFile();
        acceptFile(f);
        break;
      }
    }
  });

  // Prevent browser opening the file when dropped outside; accept drops on panel
  panel.addEventListener("dragover", (e) => e.preventDefault());
  panel.addEventListener("drop", (e) => {
    e.preventDefault();
    const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (f) acceptFile(f);
  });

  panel.querySelector("[data-cancel]").onclick = () => {
    if (objectUrl) URL.revokeObjectURL(objectUrl);
    panel.remove();
    activeImagePanel = null;
  };

  // Pre-load a file dropped directly onto an AI image placeholder
  if (preselectedFile) {
    acceptFile(preselectedFile);
  }

  const unlockActions = () => { refreshWorkflowActionAvailability(); };

  const persistSection = async (raw, label) => {
    const userId = getWorkflowUserId();
    const projectId = container.dataset.projectId;
    const orderNo = Number(container.dataset.orderNo || 0);
    if (!userId || !projectId) throw new Error("Sign in and open a saved paper before adding images.");
    const d = await workflowJSON("/pull-next", {
      user_id: userId,
      project_id: projectId,
      action: "edit",
      order_no: orderNo,
      content: raw,
      inline_enabled: false
    }, "Could not save the image into this section.");
    // Prefer server-echoed result so we keep exactly what was sanitized/stored
    if (d && d.result) {
      container.dataset.raw = d.result;
      return d.result;
    }
    return raw;
  };

  const updateLocalHistory = (raw) => {
    try {
      const orderNo = Number(container.dataset.orderNo || 0);
      const projectId = container.dataset.projectId;
      if (Array.isArray(activeChatHistory)) {
        for (let i = activeChatHistory.length - 1; i >= 0; i--) {
          const h = activeChatHistory[i];
          if (h && h.workflow && String(h.project_id) === String(projectId) && Number(h.order_no) === orderNo) {
            h.result = raw;
            break;
          }
        }
        if (typeof saveChatSession === "function") saveChatSession();
      }
    } catch (_) {}
  };

  panel.querySelector("[data-upload]").onclick = async () => {
    if (!selectedFile) {
      status.textContent = "Please choose an image first (click or drop one).";
      status.className = "status error";
      return;
    }
    const caption = (panel.querySelector("#tpImageCaption").value || "").trim();
    const btn = panel.querySelector("[data-upload]");
    btn.disabled = true;
    btn.textContent = "Uploading…";
    status.textContent = "Uploading to image to termpapaer…";
    status.className = "status";

    try {
      const form = new FormData();
      form.append("image", selectedFile);
      form.append("user_id", getWorkflowUserId() || "");
      form.append("project_id", container.dataset.projectId || "");
      form.append("order_no", container.dataset.orderNo || "0");

      const res = await fetch(`${API_URL}/upload-image`, { method: "POST", body: form });
      let data = {};
      try { data = await res.json(); } catch (_) {}
      if (!res.ok || !data.url) throw new Error(data.error || `Upload failed (${res.status}).`);

      // Cache in local image library for Dashboard reuse + offline list
      try {
        const uidLib = getWorkflowUserId() || localStorage.getItem("user_id") || "guest";
        const key = "ms_image_library_" + uidLib;
        const prev = JSON.parse(localStorage.getItem(key) || "[]");
        prev.unshift({
          url: data.url,
          display_url: data.display_url || data.url,
          filename: (selectedFile && selectedFile.name) || "image",
          created_at: new Date().toISOString()
        });
        localStorage.setItem(key, JSON.stringify(prev.slice(0, 80)));
      } catch (_) {}

            const { label } = nextFigureLabel(container);
      const mainLabel = placeholderMain;
      const figHtml = buildFigureHTML(data.url, label, caption, 70, mainLabel, !!targetPlaceholder);

      let baseHtml;
      const currentRaw = container.dataset.raw || "";
      if (currentRaw.startsWith("[[TEMPAPER_RICH_HTML]]")) {
        baseHtml = currentRaw.slice("[[TEMPAPER_RICH_HTML]]".length);
      } else {
        baseHtml = markdownToHTML(cleanPaperText(currentRaw));
      }
      let nextHtml = baseHtml;
      if (targetPlaceholder) {
        const temp = document.createElement("div");
        temp.innerHTML = baseHtml;
        const target = [...temp.querySelectorAll(".tp-image-placeholder")].find(node => node.dataset.placeholderId === targetPlaceholder.dataset.placeholderId);
        if (target) {
          const figureNode = document.createElement("div");
          figureNode.innerHTML = figHtml;
          target.replaceWith(figureNode.firstElementChild);
          nextHtml = temp.innerHTML;
        } else {
          nextHtml += figHtml;
        }
      } else {
        nextHtml += figHtml;
      }
      let raw = "[[TEMPAPER_RICH_HTML]]" + nextHtml;
      container.dataset.raw = raw;

      // Fresh action bar + figure bind (never clone outerHTML with dead buttons)
      rerenderWorkflowSection(container, raw);
      unlockActions();

      status.textContent = "Saving image into this section…";
      try {
        raw = await persistSection(raw, label);
        rerenderWorkflowSection(container, raw);
        unlockActions();
        updateLocalHistory(raw);
        status.textContent = targetPlaceholder ? `Image added under ${mainLabel || label}.` : `Saved as ${label}. Drag to place it anywhere in this chapter.`;
        status.className = "status success";
        addWorkflowStatus(targetPlaceholder ? `${mainLabel || label} illustration saved at its suggested position.` : `${label} saved in this section. You can move it to the position you prefer.`);
        refreshWorkflowActionAvailability();
        try { await refreshListOfFigures(); } catch(_){}
      } catch (saveErr) {
        status.textContent = `Image shown locally but server save failed: ${saveErr.message}. Click Edit → Commit or Resend to retry.`;
        status.className = "status error";
        unlockActions();
      }

      setTimeout(() => { if (panel.parentNode) { panel.remove(); activeImagePanel = null; } }, 2400);
    } catch (err) {
      let msg = err.message || "Upload failed.";
      if (/failed to fetch|networkerror|load failed/i.test(msg)) {
        msg = "Could not reach the upload server. Confirm the API is online and IMGBB_API_KEY is set on Render.";
      }
      status.textContent = msg;
      status.className = "status error";
      btn.disabled = false;
      btn.textContent = "Upload & Insert";
      unlockActions();
    }
  };
}


function content_plain_text_for_count(value) {
  const v = String(value || "");
  if (v.startsWith("[[TEMPAPER_RICH_HTML]]")) {
    const tmp = document.createElement("div");
    tmp.innerHTML = v.slice("[[TEMPAPER_RICH_HTML]]".length);
    return (tmp.textContent || "").trim();
  }
  return v;
}

function bindFigureInteractions(root) {
  const scope = root || document;
  scope.querySelectorAll(".tp-figure").forEach(fig => {
    // Restore width from data-fig-width
    const widthAttr = fig.getAttribute("data-fig-width") || fig.dataset.figWidth;
    if (widthAttr) {
      const w = Math.max(20, Math.min(100, parseFloat(widthAttr) || 70));
      fig.style.width = w + "%";
      fig.style.maxWidth = "100%";
      if (!fig.style.marginLeft) fig.style.marginLeft = "auto";
      if (!fig.style.marginRight) fig.style.marginRight = "auto";
    }
    // Always ensure handles exist
    if (!fig.querySelector(".tp-figure-handles")) {
      const h = document.createElement("div");
      h.className = "tp-figure-handles";
      h.innerHTML = '<div class="tp-handle move" title="Drag to move (including to another page)"></div><div class="tp-handle resize" title="Resize (keep aspect ratio)"></div><div class="tp-handle delete" title="Delete">×</div>';
      fig.appendChild(h);
    }
    if (fig.dataset.bound === "1") return;
    fig.dataset.bound = "1";

    const moveH = fig.querySelector(".tp-handle.move");
    const resizeH = fig.querySelector(".tp-handle.resize");
    const delH = fig.querySelector(".tp-handle.delete");

    fig.addEventListener("click", (e) => {
      if (e.target.closest(".tp-handle")) return;
      document.querySelectorAll(".tp-figure.selected").forEach(f => f.classList.remove("selected"));
      fig.classList.add("selected");
    });

    if (delH) {
      delH.addEventListener("click", async (e) => {
        e.stopPropagation();
        if (!confirm("Delete this figure?")) return;
        const card = e.target.closest(".chat-msg") || (root && root.closest ? root.closest(".chat-msg") : null) || root;
        fig.remove();
        if (card && card.classList && card.classList.contains("chat-msg")) {
          syncSectionRawFromDOM(card);
          try {
            const userId = getWorkflowUserId();
            const projectId = card.dataset.projectId;
            const orderNo = Number(card.dataset.orderNo || 0);
            if (userId && projectId) {
              await workflowJSON("/pull-next", {
                user_id: userId, project_id: projectId, action: "edit",
                order_no: orderNo, content: card.dataset.raw, inline_enabled: false
              }, "Could not save figure deletion.");
            }
            try { await refreshListOfFigures(); } catch(_){}
          } catch (_) {}
        }
      });
    }

    // Move: reorder within page OR move to another page of the same section
    if (moveH) {
      const begin = (e) => {
        e.preventDefault(); e.stopPropagation();
        fig.classList.add("selected");
        const clientX0 = e.touches ? e.touches[0].clientX : e.clientX;
        const clientY0 = e.touches ? e.touches[0].clientY : e.clientY;
        const style = window.getComputedStyle(fig);
        const startMargin = parseFloat(style.marginLeft) || 0;
        const card = fig.closest(".chat-msg");
        let lastSwapY = clientY0;

        const onMove = (ev) => {
          const pt = ev.touches ? ev.touches[0] : ev;
          const dx = pt.clientX - clientX0;
          const dy = pt.clientY - clientY0;
          fig.style.marginLeft = Math.max(0, startMargin + dx) + "px";
          fig.style.marginRight = "auto";

          // Cross-page: if pointer is over a different .a4-content in the same card, move the figure there
          if (card) {
            const contents = [...card.querySelectorAll(".a4-content")];
            const under = document.elementFromPoint(pt.clientX, pt.clientY);
            const targetContent = under && under.closest ? under.closest(".a4-content") : null;
            if (targetContent && contents.includes(targetContent) && targetContent !== fig.closest(".a4-content")) {
              // Insert at end of target page content (user can then fine-tune)
              targetContent.appendChild(fig);
              lastSwapY = pt.clientY;
              if (ev.cancelable) ev.preventDefault();
              return;
            }
          }

          // Same-page reorder among block siblings
          const contentRoot = fig.closest(".a4-content") || fig.parentElement;
          if (Math.abs(pt.clientY - lastSwapY) > 28 && contentRoot) {
            const blocks = [...contentRoot.children].filter(n => n.nodeType === 1);
            const idx = blocks.indexOf(fig);
            if (idx >= 0) {
              if (pt.clientY < lastSwapY && idx > 0) {
                contentRoot.insertBefore(fig, blocks[idx - 1]);
                lastSwapY = pt.clientY;
              } else if (pt.clientY > lastSwapY && idx < blocks.length - 1) {
                const next = blocks[idx + 1];
                if (next.nextSibling) contentRoot.insertBefore(fig, next.nextSibling);
                else contentRoot.appendChild(fig);
                lastSwapY = pt.clientY;
              }
            }
          }
          if (ev.cancelable) ev.preventDefault();
        };
        const onUp = () => {
          document.removeEventListener("mousemove", onMove);
          document.removeEventListener("mouseup", onUp);
          document.removeEventListener("touchmove", onMove);
          document.removeEventListener("touchend", onUp);
          const card2 = fig.closest(".chat-msg");
          if (card2) {
            syncSectionRawFromDOM(card2);
            const userId = getWorkflowUserId();
            const projectId = card2.dataset.projectId;
            const orderNo = Number(card2.dataset.orderNo || 0);
            if (userId && projectId && card2.dataset.raw) {
              workflowJSON("/pull-next", {
                user_id: userId, project_id: projectId, action: "edit",
                order_no: orderNo, content: card2.dataset.raw, inline_enabled: false
              }, "Could not save figure position.").catch(()=>{});
            }
          }
        };
        document.addEventListener("mousemove", onMove, { passive: false });
        document.addEventListener("mouseup", onUp);
        document.addEventListener("touchmove", onMove, { passive: false });
        document.addEventListener("touchend", onUp);
      };
      moveH.addEventListener("mousedown", begin);
      moveH.addEventListener("touchstart", begin, { passive: false });
    }

    if (resizeH) {
      const begin = (e) => {
        e.preventDefault(); e.stopPropagation();
        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const startW = fig.getBoundingClientRect().width;
        const parentW = (fig.parentElement && fig.parentElement.getBoundingClientRect().width) || startW;
        const onMove = (ev) => {
          const x = ev.touches ? ev.touches[0].clientX : ev.clientX;
          const dx = clientX - x;
          const newW = Math.max(120, Math.min(parentW, startW + dx));
          const pct = Math.round((newW / parentW) * 100);
          const clamped = Math.max(20, Math.min(100, pct));
          fig.style.width = clamped + "%";
          fig.setAttribute("data-fig-width", String(clamped));
          if (ev.cancelable) ev.preventDefault();
        };
        const onUp = () => {
          document.removeEventListener("mousemove", onMove);
          document.removeEventListener("mouseup", onUp);
          document.removeEventListener("touchmove", onMove);
          document.removeEventListener("touchend", onUp);
          const card = fig.closest(".chat-msg");
          if (card) {
            syncSectionRawFromDOM(card);
            const userId = getWorkflowUserId();
            const projectId = card.dataset.projectId;
            const orderNo = Number(card.dataset.orderNo || 0);
            if (userId && projectId && card.dataset.raw) {
              workflowJSON("/pull-next", {
                user_id: userId, project_id: projectId, action: "edit",
                order_no: orderNo, content: card.dataset.raw, inline_enabled: false
              }, "Could not save figure size.").catch(()=>{});
            }
          }
        };
        document.addEventListener("mousemove", onMove, { passive: false });
        document.addEventListener("mouseup", onUp);
        document.addEventListener("touchmove", onMove, { passive: false });
        document.addEventListener("touchend", onUp);
      };
      resizeH.addEventListener("mousedown", begin);
      resizeH.addEventListener("touchstart", begin, { passive: false });
    }
  });
}

document.addEventListener("click", (e) => {
  // close-resend-menus
  if (!e.target.closest("details.resend-menu")) {
    document.querySelectorAll("details.resend-menu[open]").forEach(d => { d.open = false; });
  }
  if (!e.target.closest(".tp-figure") && !e.target.closest(".tp-handle")) {
    document.querySelectorAll(".tp-figure.selected").forEach(f => f.classList.remove("selected"));
  }
});



/** Collect all figures currently rendered in the paper workspace. */
function collectAllFigures() {
  const figs = [];
  const seen = new Set();
  // Prefer figures in the merged document when present (final page numbers);
  // otherwise fall back to section cards in the main workspace.
  const mergedRoot = document.getElementById("mergedPagesRoot");
  const scope = mergedRoot
    ? mergedRoot.querySelectorAll(".tp-figure")
    : document.querySelectorAll("#chatArea .chat-msg .tp-figure");
  scope.forEach(fig => {
    // Skip empty AI placeholders that have not received an image yet
    if (fig.classList.contains("tp-image-placeholder") || fig.dataset.autoPlaceholder === "1") return;
    if (!fig.querySelector("img[src]")) return;
    const card = fig.closest(".chat-msg");
    const pageEl = fig.closest(".a4-page");
    const pageNum = pageEl ? (pageEl.querySelector(".page-number")?.textContent || "").trim() : "";
    const label = fig.dataset.figLabel || (fig.querySelector(".fig-label")?.textContent || "Figure").trim();
    let caption = (fig.querySelector(".fig-caption")?.textContent || "").trim();
    caption = caption.replace(/^Fig\.?\s*[\d.]+\s*:?\s*/i, "").trim();
    const dedupe = (label + "|" + caption).toLowerCase();
    if (seen.has(dedupe)) return;
    seen.add(dedupe);
    figs.push({ label, caption, page: pageNum, orderNo: Number(card?.dataset.orderNo || 0) });
  });
  figs.sort((a, b) => (a.orderNo - b.orderNo) || a.label.localeCompare(b.label));
  return figs;
}

/** Collect academic tables that have an explicit Table N / caption nearby. */
function collectAllTables() {
  const tables = [];
  const seen = new Set();
  const mergedRoot = document.getElementById("mergedPagesRoot");
  const tableNodes = mergedRoot
    ? mergedRoot.querySelectorAll(".tp-table-wrap, table.tp-table")
    : document.querySelectorAll("#chatArea .chat-msg .tp-table-wrap, #chatArea .chat-msg table.tp-table");
  tableNodes.forEach(node => {
    const wrap = node.classList && node.classList.contains("tp-table-wrap") ? node : (node.closest && node.closest(".tp-table-wrap")) || node;
    const table = wrap.matches && wrap.matches("table") ? wrap : (wrap.querySelector && wrap.querySelector("table"));
    if (!table) return;
    const card = wrap.closest && wrap.closest(".chat-msg");
    const pageEl = wrap.closest && wrap.closest(".a4-page");
    const pageNum = pageEl ? (pageEl.querySelector(".page-number")?.textContent || "").trim() : "";
    // Prefer explicit "Table 2.1: Caption" in a preceding/following paragraph or caption element
    let label = "";
    let caption = "";
    const prev = wrap.previousElementSibling;
    const next = wrap.nextElementSibling;
    const candidates = [prev, next, wrap.querySelector(".table-caption"), wrap.querySelector("caption")]
      .filter(Boolean)
      .map(el => (el.textContent || "").replace(/\s+/g, " ").trim());
    for (const text of candidates) {
      const m = text.match(/^(?:Table|Tbl\.?)\s*([\d.]+)\s*[:.\-–—]?\s*(.*)$/i);
      if (m) {
        label = `Table ${m[1]}`;
        caption = (m[2] || "").trim();
        break;
      }
    }
    if (!label) {
      // Fallback: numbered table by chapter order if the chapter card is known
      const chap = getChapterNumberFromTitle(card?.dataset?.title || "") || Number(card?.dataset?.orderNo || 0) || 0;
      if (!chap) return; // skip uncaptioned tables rather than inventing TOC noise
      const key = String(chap);
      // sequential index within this chapter among already collected
      const idx = tables.filter(t => t.label.startsWith(`Table ${chap}.`)).length + 1;
      label = `Table ${chap}.${idx}`;
      // Use first header cell text as a soft caption when available
      const th = table.querySelector("thead th, tr th");
      caption = th ? (th.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80) : "";
    }
    const dedupe = (label + "|" + caption).toLowerCase();
    if (seen.has(dedupe)) return;
    seen.add(dedupe);
    tables.push({ label, caption, page: pageNum, orderNo: Number(card?.dataset.orderNo || 0) });
  });
  tables.sort((a, b) => (a.orderNo - b.orderNo) || a.label.localeCompare(b.label));
  return tables;
}

function buildListOfFiguresPlain(figs) {
  if (!figs.length) return "";
  const lines = figs.map(f => {
    const left = `${f.label}${f.caption ? ": " + f.caption : ""}`;
    const page = String(f.page || "").trim();
    return page ? `${left}  ........  ${page}` : left;
  });
  return ["List of Figures", ...lines].join("\n");
}

function buildListOfTablesPlain(tables) {
  if (!tables.length) return "";
  const lines = tables.map(t => {
    const left = `${t.label}${t.caption ? ": " + t.caption : ""}`;
    const page = String(t.page || "").trim();
    return page ? `${left}  ........  ${page}` : left;
  });
  return ["List of Tables", ...lines].join("\n");
}

/**
 * Refresh List of Figures and List of Tables inside the saved TOC card
 * whenever images/tables are present in the workspace.
 */
async function refreshListOfFigures() {
  const figs = collectAllFigures();
  const tables = collectAllTables();
  const tocCard = document.querySelector('#chatArea .chat-msg[data-kind="toc"]');
  if (!tocCard) return;

  let plain = expandJammedTocText(tocCard.dataset.raw || "");
  const lines = plain.split(/\n/);
  const cleaned = [];
  let skip = false;
  for (const line of lines) {
    const t = line.trim();
    if (/^list of (figures|tables)\b/i.test(t)) { skip = true; continue; }
    if (skip) {
      if (/^(list of (figures|tables|abbreviations)|chapter\b|conclusion|recommendations?|references?|appendix|appendices|certification|declaration|dedication|acknowledg|abstract)\b/i.test(t)) {
        skip = false;
      } else if (/^(?:Fig\.?|Figure|Table|Tbl\.?)\s*\d/i.test(t) || /\.{2,}/.test(t)) {
        continue;
      } else if (t === "") {
        continue;
      } else {
        skip = false;
      }
    }
    if (!skip) cleaned.push(line);
  }

  const blocks = [];
  const lotPlain = buildListOfTablesPlain(tables);
  const lofPlain = buildListOfFiguresPlain(figs);
  if (lotPlain) blocks.push(...lotPlain.split("\n"), "");
  if (lofPlain) blocks.push(...lofPlain.split("\n"), "");

  if (blocks.length) {
    // Insert before the first chapter entry (after preliminary lists when present)
    let insertAt = cleaned.findIndex(l => /^chapter\s+/i.test(l.trim()));
    if (insertAt < 0) insertAt = cleaned.length;
    const ab = cleaned.findIndex(l => /^list of abbreviations\b/i.test(l.trim()));
    if (ab >= 0) {
      insertAt = ab + 1;
      while (insertAt < cleaned.length && cleaned[insertAt].trim() && !/^(list of|chapter\s+)/i.test(cleaned[insertAt].trim())) insertAt++;
    }
    cleaned.splice(insertAt, 0, "", ...blocks);
  }

  const newRaw = cleaned.join("\n").replace(/\n{3,}/g, "\n\n").trim();
  tocCard.dataset.raw = newRaw;
  rerenderWorkflowSection(tocCard, newRaw, {title: tocCard.dataset.title || "Table of Contents", kind: "toc", startPage: 1});
}


async function handleWorkflowAction(button,container){
  if(workflowBusy)return;
  const action=button.dataset.action;
  if(action==="inline-toggle")return;
  if(action==="edit"){showSectionEditor(container);return;}
  if(action==="add-image"){showImagePanel(container);return;}
  if(action==="update-toc"){
    try{await updateCurrentTOC(button,container);}catch(err){alert(err.message||"TOC update failed.");}return;
  }
  const userId=getWorkflowUserId(),projectId=container.dataset.projectId,orderNo=Number(container.dataset.orderNo||0);
  if(!userId||!projectId){alert("This paper is not linked to a signed-in account.");return;}
  workflowBusy=true;const buttons=[...container.querySelectorAll("button")];buttons.forEach(b=>b.disabled=true);
  try{
    if(action==="next" && container.dataset.kind==="preliminary" && !tocGenerated){
      const td=await workflowJSON("/build-toc",{user_id:userId,prompt_code:activePromptCode},"Could not retrieve the saved table of contents.");
      if(!td.toc||!td.toc_code||td.toc_code!==activeTocCode)throw new Error("The returned TOC does not match this paper project.");
      updateDisplayedTableOfContents(td.toc);return;
    }
    if(action==="resend" || action==="resend-full" || action==="resend-local"){
      if(activePaperMerged)throw new Error("Regeneration is unavailable after the paper has been merged.");
      const mode = (action === "resend-local") ? "local" : "full";
      // Close any open resend menus
      container.querySelectorAll("details.resend-menu[open]").forEach(d => { d.open = false; });
      const currentContent = syncSectionRawFromDOM(container) || container.dataset.raw || "";
      const hasFig = !!container.querySelector('.tp-figure:not([data-auto-image="1"])') || (/class=["']?tp-figure["']?/.test(currentContent) && !/data-auto-image=["']1["']/.test(currentContent));
      if(mode === "local"){
        if(!hasFig) throw new Error("Add an image to this section first, then use Update near image.");
      }
      // Confirm a lightweight wording refinement; the backend applies only exact text patches.
      if(mode === "full"){
        const ok = confirm("Refine wording in this section? Groq will suggest small text improvements only. Existing headings, chapter structure and images will be preserved.");
        if(!ok) return;
      }
      const d=await workflowJSON("/pull-next",{
        user_id:userId,
        project_id:projectId,
        action:"resend",
        mode: mode,
        order_no:orderNo,
        content: currentContent
      }, mode === "local" ? "Could not update text near the image." : "Could not regenerate section.");
      if(!d.result)throw new Error("The server returned an empty section.");
      const title=d.title||container.dataset.title;
      container.dataset.title=title;
      rerenderWorkflowSection(container, d.result, {title, kind: container.dataset.kind});
      addWorkflowStatus(d.message || (mode === "local"
        ? "Updated only the parts that match your figure captions."
        : (hasFig ? "Full chapter rewritten. Figures were kept." : "Full chapter rewritten (no figures in this section).")));
      try { await refreshListOfFigures(); } catch(_){}
    } else if(action==="next"){
      const d=await workflowJSON("/pull-next",{user_id:userId,project_id:projectId,action:"next"},"Could not generate next section.");
      if(d.done){showMergeControl();addWorkflowStatus(d.message||"All sections have been generated.");return;}
      if(!d.result||!d.title||!Number.isInteger(Number(d.order_no)))throw new Error("The server returned an incomplete section.");
      addWorkflowSection({...d,project_id:projectId,toc_code:activeTocCode,kind:"chapter"});
      activeChatHistory.push({prompt:"Pull Next: "+d.title,result:d.result,isPaper:true,workflow:true,project_id:projectId,order_no:d.order_no,kind:"chapter"});saveChatSession();
      if (d.quality_notes && d.quality_notes.length) {
        addWorkflowStatus("Quality notes for this section (review recommended): " + d.quality_notes.join("; "));
      }
      // Sync the same saved TOC code with actual rendered page positions.
      if(activeTocCode){
        try{const tocContainer=document.querySelector('#chatArea .chat-msg[data-kind="toc"]');if(tocContainer)await updateCurrentTOC(tocContainer.querySelector('[data-action="update-toc"]'),tocContainer);}catch(syncError){addWorkflowStatus("Section saved, but TOC page numbers could not be refreshed: "+syncError.message);}
      }
    }
  }catch(err){alert(err.message||"Workflow action failed.");}
  finally{
    workflowBusy=false;
    refreshWorkflowActionAvailability();
  }
}

async function sendFloatingMessage() {
  const text = document.getElementById("aiChatInput").value.trim();
  if (!text) return;
  addFloatingMsg("user", text);
  document.getElementById("aiChatInput").value = "";
  addFloatingMsg("ai", "Thinking...");
  const codeMatch=text.match(/\b([A-Z0-9]{5})\b/i);
  const workflowUserId=getWorkflowUserId();

  try {
    if(codeMatch && workflowUserId){
      const tocRes=await fetch(`${API_URL}/build-toc`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({user_id:workflowUserId,prompt_code:codeMatch[1].toUpperCase()})});
      const tocData=await tocRes.json();
      const pending=document.getElementById("aiChatBody").lastElementChild;
      if(pending&&pending.classList.contains("ai"))pending.remove();
      if(!tocRes.ok)throw new Error(tocData.error||"Could not build table of contents.");
      addFloatingMsg("ai",`TABLE OF CONTENTS\n\n${tocData.toc}\n\nTOC code: ${tocData.toc_code}\n\nPaste both codes in the main chat:\nPROMPT: ${codeMatch[1].toUpperCase()} TOC: ${tocData.toc_code}`,true);
      await copyTextToClipboard(`PROMPT: ${codeMatch[1].toUpperCase()} TOC: ${tocData.toc_code}`);
      return;
    }
    const res = await fetch(`${API_URL}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        prompt: text,
        user_id: localStorage.getItem("user_id") || "guest",
        save: false
      })
    });
    const data = await res.json();
    const last = document.getElementById("aiChatBody").lastElementChild;
    if (last && last.classList.contains("ai")) last.remove();

    if (res.ok && data.result) {
      addFloatingMsg("ai", data.result, true);
    } else {
      addFloatingMsg("ai", data.error || "Assistant error. Try again.");
    }
  } catch (e) {
    const last = document.getElementById("aiChatBody").lastElementChild;
    if (last && last.classList.contains("ai")) last.remove();
    addFloatingMsg("ai", "Network error. Try again.");
  }
}

function addFloatingMsg(role, text, renderMarkdown=false) {
  const aiChatBody = document.getElementById("aiChatBody");
  const el = document.createElement("div");
  el.className = `ai-chat-msg ${role}`;
  if (renderMarkdown) {
    const cleaned = cleanPaperText(text);
    el.innerHTML = markdownToHTML(cleaned);
  } else {
    el.innerText = text;
  }
  aiChatBody.appendChild(el);
  aiChatBody.scrollTop = aiChatBody.scrollHeight;
}


// Keep the composer and floating assistant usable when Android's keyboard changes the visual viewport.
if (window.visualViewport) {
  const syncVisualViewport = () => {
    const composer = document.querySelector(".input-container");
    if (composer) composer.style.setProperty("--keyboard-inset", `${Math.max(0, window.innerHeight - window.visualViewport.height - window.visualViewport.offsetTop)}px`);
    const chat = document.getElementById("chatArea");
    if (chat && document.activeElement && (document.activeElement.id === "promptInput" || document.activeElement.id === "aiChatInput")) {
      requestAnimationFrame(() => { chat.scrollTop = chat.scrollHeight; });
    }
  };
  window.visualViewport.addEventListener("resize", syncVisualViewport);
  window.visualViewport.addEventListener("scroll", syncVisualViewport);
}

window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", applyTheme);
</script>
</body>
</html>
