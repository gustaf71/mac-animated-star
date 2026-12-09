import toga
from toga.style import Pack

HTML_CONTENT = """<!DOCTYPE html>
<html>
<head>
<style>
  body {
    margin: 0;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle, #111a3a 0%, #070b19 100%);
    overflow: hidden;
  }
  .star {
    width: 220px;
    height: 220px;
    cursor: pointer;
    animation: spin 6s linear infinite;
  }
  svg {
    width: 100%;
    height: 100%;
    filter: drop-shadow(0 0 18px rgba(255, 204, 25, 0.95));
  }
  @keyframes spin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
  }
</style>
</head>
<body>
  <div class="star" onclick="this.style.animationDirection = this.style.animationDirection === 'reverse' ? 'normal' : 'reverse'">
    <svg viewBox="0 0 220 220">
      <polygon points="110,10 135,76 205,79 150,123 169,191 110,152 51,191 70,123 15,79 85,76"
               fill="#ffd700" stroke="#fff5b3" stroke-width="4" stroke-linejoin="round" />
    </svg>
  </div>
</body>
</html>"""


class StarApp(toga.App):
    def startup(self):
        self.webview = toga.WebView(style=Pack(flex=1))
        self.webview.set_content("https://example.com", HTML_CONTENT)
        self.main_window = toga.MainWindow(title="Christmas Star - Toga WKWebView", size=(400, 400))
        self.main_window.content = self.webview
        self.main_window.show()


if __name__ == "__main__":
    StarApp("Christmas Star", "org.example.star").main_loop()
