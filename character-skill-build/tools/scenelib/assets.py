"""Background presets (SVG), image sizes and copying scene assets next to index.html."""
import os, re, shutil, urllib.parse

# ── PHÔNG NỀN dựng sẵn: mỗi phông là một ảnh SVG 1920 × 1080 đặt làm nền của MỘT phần tử (#wall) — HyperFrames
# không nhận clip lồng phần tử con — cùng màu sàn đi kèm. Vẽ phẳng, ít chi tiết, để nhân vật vẫn là thứ nổi nhất.
def _svg(body):
    return "data:image/svg+xml," + urllib.parse.quote(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">{body}</svg>', safe="/:=' ")


PRESETS = {
    # Phòng khám: tường xanh ngọc nhạt, cửa sổ, tủ thuốc có chữ thập, bảng đo thị lực.
    'clinic': {'floor': '#b9cfd2', 'wallDark': '#9fbfc4', 'svg': '''
        <rect width="1920" height="1080" fill="#d6ebec"/><rect y="760" width="1920" height="320" fill="#c4dfe1"/>
        <rect x="1180" y="150" width="420" height="330" rx="10" fill="#f4fbfc"/><rect x="1196" y="166" width="388" height="298" fill="#bfe3f2"/>
        <path d="M 1390 166 V 464 M 1196 315 H 1584" stroke="#f4fbfc" stroke-width="14"/><path d="M 1196 380 Q 1300 330 1400 372 T 1584 350 V 464 H 1196 Z" fill="#9ed0a8" opacity=".7"/>
        <rect x="250" y="180" width="300" height="360" rx="12" fill="#f6fbfb" stroke="#a9c9cc" stroke-width="6"/><path d="M 400 180 V 540" stroke="#a9c9cc" stroke-width="5"/>
        <path d="M 318 300 h 34 v -34 h 28 v 34 h 34 v 28 h -34 v 34 h -28 v -34 h -34 z" fill="#e2574c"/>
        <rect x="760" y="210" width="210" height="270" rx="8" fill="#ffffff" stroke="#b7cfd2" stroke-width="5"/>
        <path d="M 800 262 h 130 M 815 312 h 100 M 828 356 h 74 M 840 394 h 50 M 850 428 h 30" stroke="#7d989c" stroke-width="12" stroke-linecap="round"/>
        <rect y="742" width="1920" height="20" fill="#a9c9cc"/>'''},
    # Sảnh lễ tân: tường ấm, dải gỗ, biển chữ thập xanh, chậu cây, hai khung ảnh.
    'lobby': {'floor': '#c9b79f', 'wallDark': '#d9c7ae', 'svg': '''
        <rect width="1920" height="1080" fill="#f1e6d3"/><rect y="560" width="1920" height="210" fill="#e3d2b6"/><rect y="548" width="1920" height="14" fill="#c9b08a"/>
        <rect x="150" y="150" width="240" height="180" rx="8" fill="#ffffff" stroke="#b9a078" stroke-width="8"/><circle cx="270" cy="232" r="46" fill="#f2b56b"/><path d="M 170 312 L 240 250 L 300 300 L 340 270 L 372 312 Z" fill="#8fbf8a"/>
        <rect x="460" y="170" width="170" height="150" rx="8" fill="#ffffff" stroke="#b9a078" stroke-width="8"/><path d="M 508 262 q -16 -34 14 -40 q 8 -30 34 -8 q 30 -2 20 28 q 14 30 -22 30 z" fill="#e58b8b"/>
        <circle cx="1560" cy="250" r="96" fill="#3f9a8c"/><path d="M 1532 222 h 0 M 1538 180 h 44 v 48 h 48 v 44 h -48 v 48 h -44 v -48 h -48 v -44 h 48 z" fill="#ffffff"/>
        <path d="M 1120 760 h 110 l -14 -120 h -82 z" fill="#b97a4e"/><path d="M 1175 640 q -70 -90 -30 -210 q 30 80 30 210 M 1175 640 q 80 -70 70 -190 q -60 70 -70 190 M 1175 640 q -110 -40 -130 -130 q 90 20 130 130" fill="#5fa46a"/>
        <rect y="752" width="1920" height="18" fill="#b9a078"/>'''},
    # Phòng ở nhà: tường vàng kem, cửa sổ rèm, kệ sách, đèn cây.
    'home': {'floor': '#b98f6a', 'wallDark': '#e2cfa6', 'svg': '''
        <rect width="1920" height="1080" fill="#f3e7c6"/>
        <rect x="220" y="140" width="460" height="360" rx="10" fill="#fffaf0"/><rect x="238" y="158" width="424" height="324" fill="#bfe0f0"/><path d="M 450 158 V 482" stroke="#fffaf0" stroke-width="14"/>
        <path d="M 200 130 h 150 q -20 190 -90 380 h -60 z M 700 130 h -150 q 20 190 90 380 h 60 z" fill="#e59f8a"/><rect x="180" y="116" width="540" height="22" rx="8" fill="#9a6a4a"/>
        <rect x="1250" y="200" width="430" height="380" fill="#c99a6c"/><path d="M 1250 326 H 1680 M 1250 452 H 1680" stroke="#9a6a4a" stroke-width="12"/>
        <path d="M 1280 220 h 34 v 96 h -34 z M 1322 240 h 30 v 76 h -30 z M 1362 226 h 40 v 90 h -40 z M 1430 250 h 28 v 66 h -28 z M 1290 350 h 44 v 92 h -44 z M 1350 366 h 30 v 76 h -30 z M 1540 346 h 36 v 96 h -36 z M 1300 476 h 60 v 94 h -60 z M 1480 490 h 34 v 80 h -34 z" fill="#7fa7c9"/>
        <path d="M 1326 240 h 22 M 1434 250 h 20 M 1354 366 h 22" stroke="#e8c15a" stroke-width="8"/>
        <path d="M 960 770 V 420" stroke="#6e5a48" stroke-width="12"/><path d="M 900 420 h 120 l -24 -110 h -72 z" fill="#f2c86b"/><ellipse cx="960" cy="772" rx="60" ry="12" fill="#6e5a48"/>
        <rect y="752" width="1920" height="18" fill="#d9c08e"/>'''},
}

# Animated scene backgrounds: inline SVG layers whose named parts are moved by the
# main GSAP timeline (clouds drift, water flows, trees/crops sway, rain falls).
# Motion entries are (selector, property, keyframe values across the whole scene).
ANIMATED_BACKGROUNDS = {
    'home': {'floor': '#b98f6a', 'wallDark': '#e2cfa6', 'svg': '''
        <rect width="1920" height="1080" fill="#f3e7c6"/>
        <rect x="220" y="140" width="460" height="360" rx="10" fill="#fffaf0"/><rect x="238" y="158" width="424" height="324" fill="#bfe0f0"/>
        <g class="bg-cloud"><ellipse cx="350" cy="235" rx="70" ry="24" fill="#ffffff"/><ellipse cx="410" cy="222" rx="52" ry="20" fill="#ffffff"/></g>
        <path d="M 450 158 V 482" stroke="#fffaf0" stroke-width="14"/>
        <path class="bg-curtain" d="M 200 130 h 150 q -20 190 -90 380 h -60 z M 700 130 h -150 q 20 190 90 380 h 60 z" fill="#e59f8a"/>
        <rect x="1250" y="200" width="430" height="380" fill="#c99a6c"/><path d="M 1250 326 H 1680 M 1250 452 H 1680" stroke="#9a6a4a" stroke-width="12"/>
        <path d="M 1280 220 h 34 v 96 h -34 z M 1362 226 h 40 v 90 h -40 z M 1290 350 h 44 v 92 h -44 z M 1540 346 h 36 v 96 h -36 z" fill="#7fa7c9"/>
        <circle class="bg-lamp" cx="960" cy="360" r="70" fill="#f2c86b" opacity=".45"/><path d="M 960 770 V 420" stroke="#6e5a48" stroke-width="12"/><path d="M 900 420 h 120 l -24 -110 h -72 z" fill="#f2c86b"/>
        <rect y="760" width="1920" height="320" fill="#c99a6c"/>''',
        'motion': [('#wall .bg-cloud', 'x', [-25, 35, -25, 0]), ('#wall .bg-curtain', 'x', [0, 6, 0, -4, 0]), ('#wall .bg-lamp', 'opacity', [0.35, 0.6, 0.35, 0.55, 0.4])]},
    'mountains': {'floor': '#6fae6a', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="1560" cy="150" r="62" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="320" cy="150" rx="110" ry="34" fill="#ffffff"/><ellipse cx="410" cy="132" rx="80" ry="28" fill="#ffffff"/></g>
        <g class="bg-cloud"><ellipse cx="1120" cy="105" rx="90" ry="28" fill="#ffffff"/><ellipse cx="1195" cy="92" rx="62" ry="22" fill="#ffffff"/></g>
        <path d="M0 760 L360 360 L620 760 Z M420 760 L820 300 L1180 760 Z M980 760 L1400 380 L1920 760 Z" fill="#7d94a6"/>
        <path d="M360 360 L430 455 L360 500 L300 450 Z M820 300 L905 410 L820 465 L748 405 Z M1400 380 L1465 465 L1400 505 L1342 460 Z" fill="#ffffff"/>
        <rect y="740" width="1920" height="340" fill="#77b56b"/>
        <g class="bg-tree"><rect x="250" y="700" width="18" height="90" fill="#7a4a2b"/><circle cx="259" cy="675" r="58" fill="#3f9a55"/></g>
        <g class="bg-tree"><rect x="1650" y="710" width="18" height="90" fill="#7a4a2b"/><circle cx="1659" cy="685" r="58" fill="#3f9a55"/></g>
        <path class="bg-water" d="M0 930 Q240 900 480 930 T960 930 T1440 930 T1920 930 V1080 H0 Z" fill="#55b7d9" opacity=".9"/>''',
        'motion': [('#wall .bg-cloud', 'x', [-35, 45, -35, 0]), ('#wall .bg-sun', 'y', [0, -10, 0, -6, 0]), ('#wall .bg-tree', 'rotation', [-1.4, 1.4, -1.4, 0]), ('#wall .bg-water', 'x', [0, -55, 0, -55, 0])]},
    'river': {'floor': '#55b7d9', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="300" cy="145" r="58" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="760" cy="130" rx="105" ry="32" fill="#ffffff"/><ellipse cx="845" cy="115" rx="72" ry="25" fill="#ffffff"/></g>
        <path d="M0 760 L420 470 L760 760 Z M620 760 L1120 430 L1520 760 Z M1280 760 L1640 500 L1920 760 Z" fill="#6fae6a"/>
        <rect y="720" width="1920" height="360" fill="#55b7d9"/>
        <g class="bg-water" stroke="#dff7ff" stroke-width="10" stroke-linecap="round" fill="none"><path d="M-80 800 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/><path d="M-40 900 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/><path d="M-100 990 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/></g>
        <g class="bg-tree"><rect x="180" y="650" width="18" height="95" fill="#7a4a2b"/><circle cx="189" cy="622" r="60" fill="#3f9a55"/></g>
        <g class="bg-tree"><rect x="1710" y="650" width="18" height="95" fill="#7a4a2b"/><circle cx="1719" cy="622" r="60" fill="#3f9a55"/></g>''',
        'motion': [('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-water', 'x', [0, -70, 0, -70, 0]), ('#wall .bg-tree', 'rotation', [-1.5, 1.5, -1.5, 0]), ('#wall .bg-sun', 'y', [0, -8, 0])]},
    'fields': {'floor': '#77b56b', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="1620" cy="140" r="60" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="420" cy="140" rx="100" ry="30" fill="#ffffff"/><ellipse cx="500" cy="125" rx="68" ry="24" fill="#ffffff"/></g>
        <path d="M0 760 L520 560 L1040 760 Z M820 760 L1380 540 L1920 760 Z" fill="#8fbf7a"/>
        <rect y="740" width="1920" height="340" fill="#77b56b"/>
        <g class="bg-crop" stroke="#3f9a55" stroke-width="12" stroke-linecap="round"><path d="M180 1010 q10 -90 34 -140 M260 1015 q-6 -85 22 -135 M420 1020 q12 -95 36 -145 M620 1010 q-8 -90 24 -140 M840 1020 q10 -95 34 -145 M1080 1010 q-8 -90 24 -140 M1320 1020 q12 -95 36 -145 M1560 1010 q-8 -90 24 -140 M1760 1020 q10 -95 34 -145"/></g>
        <g class="bg-bird" stroke="#31566b" stroke-width="7" fill="none" stroke-linecap="round"><path d="M980 210 q22 -18 44 0 q22 -18 44 0"/><path d="M1120 260 q18 -15 36 0 q18 -15 36 0"/></g>''',
        'motion': [('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-crop', 'rotation', [-1.6, 1.6, -1.6, 0]), ('#wall .bg-bird', 'x', [-70, 90, -70, 0]), ('#wall .bg-sun', 'y', [0, -8, 0])]},
    'dam': {'floor': '#55b7d9', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="320" cy="145" r="58" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="1180" cy="130" rx="105" ry="32" fill="#ffffff"/><ellipse cx="1265" cy="115" rx="72" ry="25" fill="#ffffff"/></g>
        <path d="M0 760 L460 500 L820 760 Z M1050 760 L1500 480 L1920 760 Z" fill="#6fae6a"/>
        <rect y="720" width="1920" height="360" fill="#55b7d9"/>
        <path d="M760 720 h400 l55 210 H705 Z" fill="#9aa7ad"/><path d="M800 720 v210 M880 720 v210 M960 720 v210 M1040 720 v210 M1120 720 v210" stroke="#75838a" stroke-width="12"/>
        <g class="bg-water" stroke="#dff7ff" stroke-width="10" stroke-linecap="round" fill="none"><path d="M-80 950 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/><path d="M-40 1010 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/></g>
        <ellipse class="bg-mist" cx="960" cy="950" rx="260" ry="42" fill="#ffffff" opacity=".45"/>''',
        'motion': [('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-water', 'x', [0, -70, 0, -70, 0]), ('#wall .bg-mist', 'x', [-25, 25, -25, 0]), ('#wall .bg-mist', 'opacity', [0.35, 0.6, 0.35, 0.5])]},
    'jungle': {'floor': '#4e8f52', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#c9eed6"/><circle class="bg-sun" cx="1620" cy="140" r="56" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="420" cy="130" rx="95" ry="28" fill="#ffffff"/></g>
        <rect y="720" width="1920" height="360" fill="#4e8f52"/>
        <g class="bg-tree"><rect x="150" y="520" width="34" height="260" fill="#6b4427"/><circle cx="167" cy="470" r="130" fill="#2f7d43"/><circle cx="90" cy="540" r="85" fill="#3f9a55"/><circle cx="250" cy="540" r="90" fill="#3f9a55"/></g>
        <g class="bg-tree"><rect x="1720" y="520" width="34" height="260" fill="#6b4427"/><circle cx="1737" cy="470" r="130" fill="#2f7d43"/><circle cx="1660" cy="540" r="85" fill="#3f9a55"/><circle cx="1820" cy="540" r="90" fill="#3f9a55"/></g>
        <g class="bg-tree"><rect x="930" y="600" width="24" height="180" fill="#6b4427"/><circle cx="942" cy="560" r="92" fill="#2f7d43"/></g>
        <g class="bg-bird" stroke="#31566b" stroke-width="7" fill="none" stroke-linecap="round"><path d="M760 220 q22 -18 44 0 q22 -18 44 0"/></g>''',
        'motion': [('#wall .bg-tree', 'rotation', [-1.3, 1.3, -1.3, 0]), ('#wall .bg-cloud', 'x', [-25, 35, -25, 0]), ('#wall .bg-bird', 'x', [-60, 80, -60, 0])]},
    'village': {'floor': '#c9a876', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="300" cy="145" r="58" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="900" cy="130" rx="105" ry="32" fill="#ffffff"/></g>
        <rect y="740" width="1920" height="340" fill="#c9a876"/>
        <g><rect x="220" y="560" width="300" height="210" fill="#f2d5a0"/><path d="M190 560 L370 430 L550 560 Z" fill="#b65c38"/><rect x="340" y="650" width="70" height="120" fill="#7a4a2b"/></g>
        <g><rect x="1380" y="560" width="300" height="210" fill="#f7e3b0"/><path d="M1350 560 L1530 430 L1710 560 Z" fill="#b65c38"/><rect x="1500" y="650" width="70" height="120" fill="#7a4a2b"/></g>
        <g class="bg-smoke" fill="#ffffff" opacity=".65"><circle cx="455" cy="430" r="24"/><circle cx="485" cy="390" r="30"/><circle cx="520" cy="345" r="36"/></g>
        <g class="bg-tree"><rect x="930" y="650" width="20" height="120" fill="#7a4a2b"/><circle cx="940" cy="620" r="70" fill="#3f9a55"/></g>''',
        'motion': [('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-smoke', 'y', [0, -35, 0, -20, 0]), ('#wall .bg-smoke', 'opacity', [0.45, 0.7, 0.45, 0.6]), ('#wall .bg-tree', 'rotation', [-1.4, 1.4, -1.4, 0])]},
    'night': {'floor': '#2c4a63', 'wallDark': '#10283d', 'svg': '''
        <rect width="1920" height="1080" fill="#10283d"/><circle class="bg-moon" cx="1560" cy="160" r="58" fill="#f7e8a0"/>
        <g class="bg-star" fill="#ffffff"><circle cx="240" cy="150" r="6"/><circle cx="520" cy="240" r="5"/><circle cx="820" cy="130" r="6"/><circle cx="1120" cy="230" r="5"/><circle cx="1780" cy="280" r="6"/></g>
        <path d="M0 760 L520 560 L1040 760 Z M820 760 L1380 540 L1920 760 Z" fill="#24465e"/>
        <rect y="740" width="1920" height="340" fill="#2c4a63"/>
        <g class="bg-tree"><rect x="250" y="650" width="20" height="120" fill="#1d2f3d"/><circle cx="260" cy="620" r="70" fill="#1f5c3d"/></g>
        <g class="bg-tree"><rect x="1650" y="650" width="20" height="120" fill="#1d2f3d"/><circle cx="1660" cy="620" r="70" fill="#1f5c3d"/></g>''',
        'motion': [('#wall .bg-star', 'opacity', [0.45, 1, 0.45, 0.85, 0.6]), ('#wall .bg-moon', 'y', [0, -8, 0]), ('#wall .bg-tree', 'rotation', [-1.2, 1.2, -1.2, 0])]},
    'rain': {'floor': '#5d7d8c', 'wallDark': '#8fb6c9', 'svg': '''
        <rect width="1920" height="1080" fill="#9fc4d8"/>
        <g class="bg-cloud" fill="#eef7fb"><ellipse cx="420" cy="150" rx="150" ry="44"/><ellipse cx="1050" cy="120" rx="170" ry="48"/><ellipse cx="1600" cy="160" rx="140" ry="40"/></g>
        <path d="M0 760 L520 560 L1040 760 Z M820 760 L1380 540 L1920 760 Z" fill="#6f9a72"/>
        <rect y="740" width="1920" height="340" fill="#5d7d8c"/>
        <g class="bg-rain" stroke="#dff4ff" stroke-width="8" stroke-linecap="round"><path d="M220 300 l-28 70 M420 280 l-28 70 M640 310 l-28 70 M860 285 l-28 70 M1080 310 l-28 70 M1300 285 l-28 70 M1520 310 l-28 70 M1740 285 l-28 70 M320 470 l-28 70 M760 470 l-28 70 M1200 470 l-28 70 M1640 470 l-28 70"/></g>
        <g class="bg-tree"><rect x="250" y="650" width="20" height="120" fill="#5d4630"/><circle cx="260" cy="620" r="70" fill="#2f7d43"/></g>''',
        'motion': [('#wall .bg-rain', 'y', [0, 55, 0, 55, 0]), ('#wall .bg-rain', 'opacity', [0.55, 0.95, 0.55, 0.85]), ('#wall .bg-cloud', 'x', [-25, 35, -25, 0]), ('#wall .bg-tree', 'rotation', [-1.6, 1.6, -1.6, 0])]},
    'desert': {'floor': '#e3bd72', 'wallDark': '#f2d38a', 'svg': '''
        <rect width="1920" height="1080" fill="#ffe6a8"/><circle class="bg-sun" cx="1560" cy="150" r="66" fill="#ffb84d"/>
        <g class="bg-cloud"><ellipse cx="420" cy="140" rx="95" ry="28" fill="#fff7dd"/></g>
        <path d="M0 780 Q480 640 960 780 T1920 780 V1080 H0 Z" fill="#e3bd72"/>
        <path class="bg-sand" d="M0 900 Q480 820 960 900 T1920 900" stroke="#c99a4e" stroke-width="14" fill="none"/>
        <g class="bg-tree"><rect x="300" y="650" width="26" height="150" rx="13" fill="#3f9a55"/><path d="M313 700 q-70 -10 -70 -80 M313 680 q70 -10 70 -80" stroke="#3f9a55" stroke-width="24" fill="none" stroke-linecap="round"/></g>
        <g class="bg-tree"><rect x="1640" y="680" width="22" height="120" rx="11" fill="#3f9a55"/><path d="M1651 720 q-55 -8 -55 -65 M1651 705 q55 -8 55 -65" stroke="#3f9a55" stroke-width="20" fill="none" stroke-linecap="round"/></g>''',
        'motion': [('#wall .bg-cloud', 'x', [-25, 35, -25, 0]), ('#wall .bg-sand', 'x', [0, -45, 0, -45, 0]), ('#wall .bg-sun', 'y', [0, -8, 0]), ('#wall .bg-tree', 'rotation', [-1, 1, -1, 0])]},
    'sea': {'floor': '#55b7d9', 'wallDark': '#9fd0e6', 'svg': '''
        <rect width="1920" height="1080" fill="#bfe6f7"/><circle class="bg-sun" cx="300" cy="145" r="58" fill="#ffd94d"/>
        <g class="bg-cloud"><ellipse cx="1050" cy="130" rx="105" ry="32" fill="#ffffff"/></g>
        <rect y="560" width="1920" height="520" fill="#55b7d9"/>
        <g class="bg-water" stroke="#dff7ff" stroke-width="10" stroke-linecap="round" fill="none"><path d="M-80 650 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/><path d="M-40 760 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/><path d="M-100 880 q70 -22 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0"/></g>
        <path d="M0 980 Q480 920 960 980 T1920 980 V1080 H0 Z" fill="#e3bd72"/>
        <g class="bg-bird" stroke="#31566b" stroke-width="7" fill="none" stroke-linecap="round"><path d="M760 230 q22 -18 44 0 q22 -18 44 0"/></g>''',
        'motion': [('#wall .bg-water', 'x', [0, -70, 0, -70, 0]), ('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-bird', 'x', [-60, 80, -60, 0]), ('#wall .bg-sun', 'y', [0, -8, 0])]},
    'cave': {'floor': '#5d5148', 'wallDark': '#3b332c', 'svg': '''
        <rect width="1920" height="1080" fill="#4a4038"/>
        <path d="M0 0 H1920 V1080 H0 Z M560 1080 V520 Q560 250 960 250 Q1360 250 1360 520 V1080 Z" fill="#6b5d50" fill-rule="evenodd"/>
        <path d="M560 1080 V520 Q560 250 960 250 Q1360 250 1360 520 V1080" fill="none" stroke="#2f2822" stroke-width="26"/>
        <g class="bg-crystal" fill="#9fe8ff"><path d="M300 820 l45 -130 l45 130 Z"/><path d="M1530 820 l45 -130 l45 130 Z"/></g>
        <circle class="bg-lamp" cx="960" cy="420" r="90" fill="#ffd94d" opacity=".28"/>
        <rect y="900" width="1920" height="180" fill="#5d5148"/>''',
        'motion': [('#wall .bg-crystal', 'opacity', [0.55, 1, 0.55, 0.85]), ('#wall .bg-lamp', 'opacity', [0.2, 0.42, 0.2, 0.35]), ('#wall .bg-crystal', 'y', [0, -6, 0])]},
    'ruins': {'floor': '#b49b72', 'wallDark': '#d9c7a0', 'svg': '''
        <rect width="1920" height="1080" fill="#f2dfae"/><circle class="bg-sun" cx="1560" cy="150" r="60" fill="#ffb84d"/>
        <g class="bg-cloud"><ellipse cx="420" cy="140" rx="100" ry="30" fill="#fff7dd"/></g>
        <rect y="740" width="1920" height="340" fill="#b49b72"/>
        <g fill="#cbb287"><rect x="260" y="470" width="90" height="300"/><rect x="430" y="520" width="90" height="250"/><rect x="1400" y="470" width="90" height="300"/><rect x="1570" y="540" width="90" height="230"/><rect x="220" y="430" width="1500" height="42"/></g>
        <path d="M760 770 V560 L960 430 L1160 560 V770 Z" fill="#cbb287"/><rect x="910" y="620" width="100" height="150" fill="#6b5636"/>
        <g class="bg-tree"><rect x="820" y="660" width="18" height="110" fill="#7a4a2b"/><circle cx="829" cy="632" r="58" fill="#3f9a55"/></g>
        <g class="bg-bird" stroke="#6b5636" stroke-width="7" fill="none" stroke-linecap="round"><path d="M980 230 q22 -18 44 0 q22 -18 44 0"/></g>''',
        'motion': [('#wall .bg-cloud', 'x', [-30, 40, -30, 0]), ('#wall .bg-tree', 'rotation', [-1.4, 1.4, -1.4, 0]), ('#wall .bg-bird', 'x', [-60, 80, -60, 0]), ('#wall .bg-sun', 'y', [0, -8, 0])]},
}


def svg_size(head):
    """(width, height) of an SVG from its root <svg> tag: the width / height attributes when they are plain numbers
    (or px), else the viewBox; None when neither says. `head` is the start of the file as bytes."""
    text = head.decode('utf-8', 'ignore')
    tag = re.search(r'<svg\b[^>]*>', re.sub(r'<!--.*?-->', '', text, flags=re.S))
    if not tag: return None
    attr = lambda name: (re.search(rf'\s{name}\s*=\s*["\']([^"\']*)["\']', tag.group(0)) or [None, None])[1]
    number = lambda value: float(value[:-2] if value.endswith('px') else value) if value and re.fullmatch(r'\s*[\d.]+(px)?\s*', value) else None
    width, height = number(attr('width')), number(attr('height'))
    box = [float(v) for v in re.split(r'[\s,]+', (attr('viewBox') or '').strip()) if v] if attr('viewBox') else []
    if len(box) == 4 and box[2] > 0 and box[3] > 0:
        if width and not height: height = width * box[3] / box[2]
        if height and not width: width = height * box[2] / box[3]
        if not width and not height: width, height = box[2], box[3]
    return (round(width), round(height)) if width and height else None


def image_size(path):
    """(width, height) in px read from the file's header — PNG, JPEG, GIF, WebP, or SVG (its width / height or viewBox);
    None for anything else."""
    with open(path, 'rb') as fh: head = fh.read(64 * 1024)
    if b'<svg' in head[:4096] or path.lower().endswith('.svg'): return svg_size(head)
    if head[:8] == b'\x89PNG\r\n\x1a\n': return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
    if head[:6] in (b'GIF87a', b'GIF89a'): return int.from_bytes(head[6:8], 'little'), int.from_bytes(head[8:10], 'little')
    if head[:4] == b'RIFF' and head[8:12] == b'WEBP':
        kind = head[12:16]
        if kind == b'VP8X': return 1 + int.from_bytes(head[24:27], 'little'), 1 + int.from_bytes(head[27:30], 'little')
        if kind == b'VP8 ': return int.from_bytes(head[26:28], 'little') & 0x3FFF, int.from_bytes(head[28:30], 'little') & 0x3FFF
        if kind == b'VP8L':
            bits = int.from_bytes(head[21:25], 'little'); return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if head[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(head):
            if head[i] != 0xFF: i += 1; continue
            marker, length = head[i + 1], int.from_bytes(head[i + 2:i + 4], 'big')
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(head[i + 7:i + 9], 'big'), int.from_bytes(head[i + 5:i + 7], 'big')
            i += 2 + length
    return None


def copy_asset(base, out, rel, copied):
    """Copy a picture the scene names into the output folder and return the name to use for it.
    Two different files with the same name (props/a/sprite.png, props/b/sprite.png) get distinct names
    (sprite.png, sprite-2.png) instead of overwriting each other; the same file named twice is copied once."""
    source = os.path.abspath(os.path.join(base, rel))
    if source in copied: return copied[source]
    stem, ext = os.path.splitext(os.path.basename(rel)); name, n = stem + ext, 1
    while name in copied.values(): n += 1; name = f'{stem}-{n}{ext}'
    copied[source] = name
    if source != os.path.abspath(os.path.join(out, name)): shutil.copy(source, os.path.join(out, name))
    return name
