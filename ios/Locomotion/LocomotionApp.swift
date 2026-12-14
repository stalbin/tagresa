import SafariServices
import SwiftUI
import WebKit

/// Visar prototypen (web/index.html i appen) i en WKWebView.
///
/// Sidan läses från en lokal fil; anropen till Transitous och Frankfurter fungerar eftersom de tillåter alla ursprung (CORS *),
/// och inställningarna sparas i webbvyns localStorage. Webbsidor (biljettsajter, policyn) öppnas i Safari-vy ovanpå appen,
/// som stängs med Stäng uppe till vänster; mejllänkar öppnas i Mail.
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
        // Appens egna filer visas i webbvyn; allt annat i huvudramen öppnas ovanpå appen eller i Mail osv.
        func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            guard let url = action.request.url else { return decisionHandler(.cancel) }
            if url.isFileURL || url.scheme == "about" || action.targetFrame?.isMainFrame == false {
                return decisionHandler(.allow)
            }
            open(url, from: webView)
            decisionHandler(.cancel)
        }

        // target="_blank": öppna ovanpå appen i stället för ett nytt fönster
        func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                     for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
            if let url = action.request.url { open(url, from: webView) }
            return nil
        }

        /// http(s) öppnas i SFSafariViewController (Safari ovanpå appen, med Stäng-knapp); mailto m.fl. i sin egen app.
        private func open(_ url: URL, from webView: WKWebView) {
            guard url.scheme == "http" || url.scheme == "https", var top = webView.window?.rootViewController else {
                UIApplication.shared.open(url)
                return
            }
            while let next = top.presentedViewController { top = next }
            let safari = SFSafariViewController(url: url)
            safari.dismissButtonStyle = .close
            top.present(safari, animated: true)
        }
    }
}
