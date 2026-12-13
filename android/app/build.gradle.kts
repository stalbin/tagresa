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
        // Testappen har eget id så att den kan ligga bredvid en framtida butiksversion
        applicationId = "com.claraverba.tagresa.test"
        minSdk = 26
        targetSdk = 36
        versionCode = (System.getenv("VERSION_CODE") ?: "1").toInt()
        versionName = "0.1." + (System.getenv("VERSION_CODE") ?: "0")
    }

    // Fast testnyckel (bara för testappen, aldrig för butiken) så att varje bygge kan installeras ovanpå det förra
    signingConfigs {
        getByName("debug") {
            storeFile = rootProject.file("test-debug.keystore")
            storePassword = "android"
            keyAlias = "androiddebugkey"
            keyPassword = "android"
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
}
