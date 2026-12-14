// Android-skal för prototypen: visar ../prototyp (index.html, stations.js, lang/) i en WebView.
// Webbfilerna kopieras in vid bygget, så appen fungerar utan egen server.
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val webDir = layout.buildDirectory.dir("generated/web")
val kopieraWebb by tasks.registering(Sync::class) {
    from(rootProject.file("../prototyp")) {
        include("index.html", "stations.js", "lang/**")
    }
    into(webDir.map { it.dir("web") })
}

android {
    namespace = "com.claraverba.tagresa"
    compileSdk = 36

    defaultConfig {
        // Paketnamnet i Google Play (går inte att ändra efter första uppladdningen)
        applicationId = "com.claraverba.tagresa"
        minSdk = 26
        targetSdk = 36
        versionCode = (System.getenv("VERSION_CODE") ?: "1").toInt()
        versionName = "0.1." + (System.getenv("VERSION_CODE") ?: "0")
    }

    // Uppladdningsnyckeln för Play kommer från GitHub-hemligheterna (se .github/workflows/android-play.yml)
    val keystoreFile = System.getenv("KEYSTORE_FILE")

    // Fast testnyckel (bara för testappen, aldrig för butiken) så att varje bygge kan installeras ovanpå det förra
    signingConfigs {
        getByName("debug") {
            storeFile = rootProject.file("test-debug.keystore")
            storePassword = "android"
            keyAlias = "androiddebugkey"
            keyPassword = "android"
        }
        if (keystoreFile != null) {
            create("release") {
                storeFile = file(keystoreFile)
                storePassword = System.getenv("KEYSTORE_PASSWORD")
                keyAlias = System.getenv("KEY_ALIAS")
                keyPassword = System.getenv("KEY_PASSWORD")
            }
        }
    }

    buildTypes {
        getByName("debug") {
            // Testappen har eget id och namn så att den kan ligga bredvid butiksversionen
            applicationIdSuffix = ".test"
            resValue("string", "app_name", "Locomotion test")
        }
        getByName("release") {
            isMinifyEnabled = false
            resValue("string", "app_name", "Locomotion")
            if (keystoreFile != null) signingConfig = signingConfigs.getByName("release")
        }
    }

    sourceSets["main"].assets.srcDir(webDir)

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

kotlin {
    jvmToolchain(17)
}

tasks.named("preBuild") { dependsOn(kopieraWebb) }

dependencies {
    implementation("androidx.core:core-ktx:1.16.0")
    implementation("androidx.activity:activity-ktx:1.10.1")
    implementation("androidx.webkit:webkit:1.14.0")
    implementation("androidx.browser:browser:1.8.0")
}
