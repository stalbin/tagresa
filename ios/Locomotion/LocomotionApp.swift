import SwiftUI
import WebKit

/// Visar prototypen (web/index.html i appen) i en WKWebView.
///
/// Sidan läses från en lokal fil; anropen till Transitous och Frankfurter fungerar eftersom de tillåter alla ursprung (CORS *),
/// och inställningarna sparas i webbvyns localStorage. Alla andra länkar (biljettsajter, policyn, mejl) öppnas utanför appen.
@main
struct LocomotionApp: App {
    var body: some Scene {
        WindowGroup {
            WebView()
                .background(Color(Self.phone).ignoresSafeArea())
        }
    }

    /// Samma bakgrund som appens sida (--phone): vit, eller mörk i mörkt läge.
    static let phone = UIColor { t in
        t.userInterfaceStyle == .dark ? UIColor(red: 0x15 / 255, green: 0x1c / 255, blue: 0x19 / 255, alpha: 1) : .white
    }
}

struct WebView: UIViewRepresentable {
    func makeCoordinator() -> Coordinator { Coordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.websiteDataStore = .default()
        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = context.coordinator
        web.uiDelegate = context.coordinator
        web.allowsBackForwardNavigationGestures = true
        web.isOpaque = false
        web.backgroundColor = LocomotionApp.phone
        web.scrollView.backgroundColor = LocomotionApp.phone
        if let index = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "web") {
            web.loadFileURL(index, allowingReadAccessTo: index.deletingLastPathComponent())
        }
        return web
    }

    func updateUIView(_ web: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate, WKUIDelegate {
        // Appens egna filer visas i webbvyn; allt annat i huvudramen öppnas i Safari, Mail osv.
        func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            guard let url = action.request.url else { return decisionHandler(.cancel) }
            if url.isFileURL || url.scheme == "about" || action.targetFrame?.isMainFrame == false {
                return decisionHandler(.allow)
            }
            UIApplication.shared.open(url)
            decisionHandler(.cancel)
        }

        // target="_blank": öppna utanför appen i stället för ett nytt fönster
        func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                     for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
            if let url = action.request.url { UIApplication.shared.open(url) }
            return nil
        }
    }
}
