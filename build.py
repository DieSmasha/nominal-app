# Writes the four pages: python3 build.py
ISSUES = "https://github.com/DieSmasha/nominal-app/issues"
def page(name, title, desc, body):
    open(name, "w").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
<header><a class="brand" href="./"><img src="img/icon.png" alt="">NOMINAL</a><a href="support.html">Support</a><a href="privacy.html">Privacy</a></header>
<main>
{body}
</main>
<footer><span>Nominal</span><a href="support.html">Support</a><a href="privacy.html">Privacy policy</a></footer>
</div>
</body>
</html>
""")

page("index.html", "Nominal: a system monitor for all your computers", "See how your Mac, Windows PC and Linux machines are doing, on the computer or from your iPhone.", """
<div class="hero">
<h1>See how all your computers are doing</h1>
<p>Nominal is a system monitor for Mac, Windows and Linux, with an iPhone app that shows every machine you own.</p>
<p class="soon">Nominal is in early testing. Download links will be here once the installers are ready for everyone.</p>
</div>
<img class="shot" src="img/desktop.webp" width="1770" height="1050" alt="The Nominal dashboard: processor, memory, network and disk graphs above a list of the busiest apps">
<section>
<h2>On your phone too</h2>
<p>Scan one code to pair your iPhone with a computer. The phone talks straight to it over an encrypted connection, on your own network.</p>
<div class="phones">
<figure><img class="shot" src="img/fleet.webp" width="620" height="1347" loading="lazy" alt="Four computers listed on an iPhone, each with processor and memory bars"><figcaption>Every machine on one screen</figcaption></figure>
<figure><img class="shot" src="img/dashboard.webp" width="620" height="1347" loading="lazy" alt="One computer's processor, memory and a 24 hour graph on an iPhone"><figcaption>Live numbers, and up to seven days back</figcaption></figure>
<figure><img class="shot" src="img/disk.webp" width="620" height="1347" loading="lazy" alt="A map of folders sized by how much disk space they use"><figcaption>What is filling the disk</figcaption></figure>
</div>
</section>
<section>
<h2>What it does</h2>
<dl>
<dt>Watches</dt><dd>Processor, memory, graphics, disks, network and temperatures, where the computer reports them.</dd>
<dt>Warns</dt><dd>Alerts for heat, low disk space, heavy use and machines that go offline, at limits you set.</dd>
<dt>Acts, if you allow it</dt><dd>Quit a stuck app, view or control the screen, or put the computer to sleep from your phone. Each computer keeps these off until you turn them on there.</dd>
<dt>Stays private</dt><dd>No account, no ads and no tracking. <a href="privacy.html">Read the privacy policy</a>.</dd>
</dl>
</section>
<section><p>The screenshots show example computers with made-up data.</p></section>
""")

page("support.html", "Nominal support", "Get help with Nominal.", f"""
<div class="doc">
<h1>Support</h1>
<p>Ask a question or report a problem on <a href="{ISSUES}">Nominal's public issue page</a>. You need a free GitHub account to post. Everyone can read what you write there, so leave out pairing codes, addresses and anything private.</p>
<h2>The phone cannot find a computer</h2>
<ul>
<li>Check that Nominal is running on the computer, and that both are on the same network.</li>
<li>On a Mac, allow Local Network access for Nominal in System Settings, under Privacy &amp; Security.</li>
<li>On Windows, allow Nominal through the firewall on private networks.</li>
<li>On Linux, allow incoming TCP connections on port 47600.</li>
</ul>
<h2>Pair a phone</h2>
<p>On the computer, open Settings, then Remote. In the iPhone app, tap the plus button and scan the code.</p>
<h2>Actions from the phone do nothing</h2>
<p>Quitting apps, viewing the screen and power controls are off at first. Turn on the ones you want in Settings, then Remote, on the computer itself.</p>
</div>
""")

page("privacy.html", "Nominal privacy policy", "What Nominal does with your data.", f"""
<div class="doc">
<h1>Privacy policy</h1>
<p>Effective December 26, 2026</p>
<p>Nominal has no account, no ads and no analytics. The only thing that passes through a server run by its developer is phone alerts, and they are encrypted so the developer cannot read them.</p>
<h2>What stays on your devices</h2>
<p>Nominal reads information about your computer, such as processor use, running apps, temperatures, network connections, and file names and sizes. It keeps this on that computer. Your phone stores the list of computers you paired. It protects their pairing keys with the iPhone's Keychain or Android's Keystore.</p>
<h2>What moves between your devices</h2>
<p>A paired phone connects directly to your computer over an encrypted connection. The computer sends the information you look at, including pictures of its screen if you allowed that. The phone sends its device name and your commands.</p>
<h2>Phone alerts</h2>
<p>If you allow notifications in the iPhone app, your computers can send alerts to it while it is closed. The computer encrypts each alert with a key that only it and your phone have. It then goes through Nominal's push service and Apple's notification service to your phone, which decrypts it. Neither service can read what it says or the name of the computer it came from.</p>
<p>To pass an alert on, the push service handles your phone's notification address from Apple, your computer's internet address and the time. It does not save or log them. It runs on Cloudflare, which handles the same information under <a href="https://www.cloudflare.com/privacypolicy/">its own privacy policy</a>.</p>
<p>You can turn this off on each computer in Settings, under Phone push, or by turning off notifications in the iPhone app.</p>
<h2>Camera and local network</h2>
<p>The phone app uses the camera only to scan a pairing code, and saves no pictures. The apps use your network to find and connect to your own computers.</p>
<h2>Checking for updates</h2>
<p>The computer app downloaded from this website asks GitHub once a day for the newest version number. It sends nothing about your computer, but GitHub can see your internet address, as with any download. You can turn this off in Settings. Copies from an app store are updated by the store instead.</p>
<h2>Services you turn on</h2>
<p>If you set up phone push with your own Apple key, alert text goes straight from your computer to Apple's notification service. If you set up a webhook or ntfy, alert text goes to the address you entered. Those services have their own privacy policies.</p>
<h2>Deleting your data</h2>
<p>Remove a computer in the phone app to erase its pairing from the phone. Uninstalling the phone app removes its settings. On a computer, delete Nominal's data folder to erase its history and pairing identity.</p>
<h2>This website</h2>
<p>This site sets no cookies and has no analytics. GitHub hosts it and may log visitors' internet addresses under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">its own privacy statement</a>. Anything you post on the public issue page is visible to everyone.</p>
<h2>Children</h2>
<p>Nominal is not aimed at children.</p>
<h2>Changes and questions</h2>
<p>Changes to this policy will be posted here with a new date. Ask questions on the <a href="{ISSUES}">public issue page</a>.</p>
</div>
""")

page("phone.html", "Nominal for your phone", "Get the Nominal app for iPhone or Android.", f"""
<div class="doc">
<h1>Nominal for your phone</h1>
<p class="soon">The iPhone and Android apps are in early testing. They will be here as soon as they are in the App Store and on Google Play.</p>
<h2>When you have the app</h2>
<ol>
<li>On the computer, click <b>I have the app</b>. Nominal shows a second code.</li>
<li>On the phone, open Nominal and tap <b>Scan to add</b>.</li>
<li>Point the phone at the code. The computer tells you when it is connected.</li>
</ol>
<p>Closed the window? On the computer, open Settings, then Remote, and click Set up a phone.</p>
<h2>It does not connect</h2>
<p>Put the phone on the same Wi-Fi as the computer, then see <a href="support.html">Support</a>.</p>
</div>
""")
