import SafariServices
import StoreKit
import SwiftUI
import WebKit

/// Visar prototypen (web/index.html i appen) i en WKWebView.
///
/// Sidan läses från en lokal fil; anropen till Transitous och Frankfurter fungerar eftersom de tillåter alla ursprung (CORS *),
/// och inställningarna sparas i webbvyns localStorage. Webbsidor (biljettsajter, policyn) öppnas i Safari-vy ovanpå appen,
/// som stängs med Stäng uppe till vänster; mejllänkar öppnas i Mail.
/// Dricks ges med köp i appen (StoreKit 2): sidan skickar meddelandet "tip", appen svarar med window.tipProducts och window.tipResult.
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
        config.userContentController.add(context.coordinator, name: "tip")
        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = context.coordinator
        web.uiDelegate = context.coordinator
        web.allowsBackForwardNavigationGestures = true
        web.isOpaque = false
        web.backgroundColor = LocomotionApp.phone
        web.scrollView.backgroundColor = LocomotionApp.phone
        context.coordinator.web = web
        if let index = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "web") {
            web.loadFileURL(index, allowingReadAccessTo: index.deletingLastPathComponent())
        }
        return web
    }

    func updateUIView(_ web: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate, WKUIDelegate, WKScriptMessageHandler {
        weak var web: WKWebView?

        // Dricks: tre förbrukningsbara köp som skapas i App Store Connect (namn och pris hämtas därifrån).
        // Dricksen låser inte upp något i appen.
        static let tipIDs = ["com.claraverba.tagresa.tip.small", "com.claraverba.tagresa.tip.medium", "com.claraverba.tagresa.tip.large"]
        private var products: [Product] = []
        private var updates: Task<Void, Never>?

        override init() {
            super.init()
            // Köp som blir klara senare (till exempel efter godkännande av förälder) avslutas här.
            updates = Task {
                for await result in Transaction.updates {
                    if case .verified(let transaction) = result { await transaction.finish() }
                }
            }
        }

        func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
            guard let body = message.body as? [String: Any], let action = body["action"] as? String else { return }
            Task { @MainActor in
                if action == "products" { await sendProducts() }
                if action == "buy", let id = body["id"] as? String { await buy(id) }
            }
        }

        @MainActor private func sendProducts() async {
            products = ((try? await Product.products(for: Self.tipIDs)) ?? []).sorted { $0.price < $1.price }
            call("tipProducts", products.map { ["id": $0.id, "name": $0.displayName, "price": $0.displayPrice] })
        }

        @MainActor private func buy(_ id: String) async {
            guard let product = products.first(where: { $0.id == id }) else { return call("tipResult", "error") }
            do {
                switch try await product.purchase() {
                case .success(let verification):
                    if case .verified(let transaction) = verification {
                        await transaction.finish()
                        call("tipResult", "ok")
                    } else {
                        call("tipResult", "error")
                    }
                case .pending: call("tipResult", "pending")
                case .userCancelled: call("tipResult", "cancel")
                @unknown default: call("tipResult", "error")
                }
            } catch {
                call("tipResult", "error")
            }
        }

        @MainActor private func call(_ function: String, _ value: Any) {
            guard let data = try? JSONSerialization.data(withJSONObject: value, options: [.fragmentsAllowed]),
                  let json = String(data: data, encoding: .utf8) else { return }
            web?.evaluateJavaScript("window.\(function) && window.\(function)(\(json))")
        }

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
