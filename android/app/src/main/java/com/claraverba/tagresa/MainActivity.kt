package com.claraverba.tagresa

import android.annotation.SuppressLint
import android.content.ActivityNotFoundException
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.enableEdgeToEdge
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.webkit.WebViewAssetLoader

/**
 * Visar prototypen (assets/web) i en WebView.
 *
 * Filerna ligger i assets/web och serveras från https://appassets.androidplatform.net/assets/web/ via WebViewAssetLoader,
 * så att localStorage och anrop till Transitous och Frankfurter fungerar som i en webbläsare.
 * Alla andra länkar (biljettsajter, policyn, mejl) öppnas utanför appen.
 */
class MainActivity : ComponentActivity() {

    private lateinit var web: WebView

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        val loader = WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this))   // /assets/x -> assets/x
            .build()

        web = WebView(this).apply {
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            settings.setSupportMultipleWindows(false)   // target="_blank" går genom shouldOverrideUrlLoading
            webViewClient = object : WebViewClient() {
                override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): WebResourceResponse? =
                    loader.shouldInterceptRequest(request.url)

                override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                    val url = request.url
                    if (url.host == ASSET_HOST) return false
                    openOutside(url)
                    return true
                }
            }
        }
        // WebView bryr sig inte om sin egen padding (innehållet ritas ändå under statusfältet),
        // så den ligger i en ram som får marginalerna i stället.
        val root = FrameLayout(this).apply {
            setBackgroundColor(0xFFFFFFFF.toInt())
            addView(web, FrameLayout.LayoutParams(FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT))
        }
        setContentView(root)

        // Kant till kant (Android 15+): håll innehållet fritt från status- och navigeringsfältet
        ViewCompat.setOnApplyWindowInsetsListener(root) { v, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout())
            val ime = insets.getInsets(WindowInsetsCompat.Type.ime())
            v.setPadding(bars.left, bars.top, bars.right, maxOf(bars.bottom, ime.bottom))
            WindowInsetsCompat.CONSUMED
        }

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (web.canGoBack()) web.goBack() else finish()
            }
        })

        if (savedInstanceState != null) web.restoreState(savedInstanceState)
        else web.loadUrl("https://$ASSET_HOST/assets/web/index.html")
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        web.saveState(outState)
    }

    private fun openOutside(url: Uri) {
        val intent = if (url.scheme == "mailto") Intent(Intent.ACTION_SENDTO, url) else Intent(Intent.ACTION_VIEW, url)
        try {
            startActivity(intent)
        } catch (_: ActivityNotFoundException) {
            // Ingen app kan öppna länken; gör ingenting
        }
    }

    private companion object {
        const val ASSET_HOST = "appassets.androidplatform.net"
    }
}
