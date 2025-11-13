import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-white to-green-50">
      {/* Navigation */}
      <nav className="border-b bg-white/80 backdrop-blur-sm">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex h-16 items-center justify-between">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
                गोहिंदी GoHindi
              </h1>
            </div>
            <div className="flex items-center gap-4">
              <Link
                href="/pricing"
                className="text-gray-700 hover:text-gray-900"
              >
                Pricing
              </Link>
              <Link
                href="/login"
                className="text-gray-700 hover:text-gray-900"
              >
                Login
              </Link>
              <Link
                href="/signup"
                className="rounded-lg bg-gradient-to-r from-orange-600 to-green-600 px-4 py-2 text-white hover:opacity-90"
              >
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <main className="mx-auto max-w-7xl px-4 py-20 sm:px-6 lg:px-8">
        <div className="text-center">
          <h1 className="text-5xl font-bold tracking-tight text-gray-900 sm:text-6xl md:text-7xl">
            Write Better{" "}
            <span className="bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
              Hindi
            </span>
          </h1>
          <p className="mx-auto mt-6 max-w-2xl text-xl text-gray-600">
            AI-powered Hindi grammar and spelling checker. Get real-time suggestions,
            fix errors, and write with confidence. Perfect for students, professionals,
            and content creators.
          </p>

          <div className="mt-10 flex items-center justify-center gap-4">
            <Link
              href="/editor"
              className="rounded-lg bg-gradient-to-r from-orange-600 to-green-600 px-8 py-4 text-lg font-semibold text-white shadow-lg hover:opacity-90 transition-opacity"
            >
              Start Writing Now
            </Link>
            <Link
              href="/pricing"
              className="rounded-lg border-2 border-gray-300 px-8 py-4 text-lg font-semibold text-gray-700 hover:border-gray-400 transition-colors"
            >
              View Pricing
            </Link>
          </div>
        </div>

        {/* Features Section */}
        <div className="mt-32 grid gap-8 md:grid-cols-3">
          <div className="rounded-xl bg-white p-8 shadow-lg">
            <div className="text-4xl mb-4">✓</div>
            <h3 className="text-xl font-bold mb-2">Grammar Checking</h3>
            <p className="text-gray-600">
              Detect subject-verb agreement, gender errors, tense mistakes, and more.
              Get instant corrections with explanations.
            </p>
          </div>

          <div className="rounded-xl bg-white p-8 shadow-lg">
            <div className="text-4xl mb-4">📝</div>
            <h3 className="text-xl font-bold mb-2">Spelling Correction</h3>
            <p className="text-gray-600">
              Fix matra errors, conjunct mistakes, and common typos in Devanagari script.
              Learn as you write.
            </p>
          </div>

          <div className="rounded-xl bg-white p-8 shadow-lg">
            <div className="text-4xl mb-4">🔄</div>
            <h3 className="text-xl font-bold mb-2">Hinglish to Hindi</h3>
            <p className="text-gray-600">
              Type "namaste" and get "नमस्ते". Smart transliteration that understands
              context and provides alternatives.
            </p>
          </div>
        </div>

        {/* Stats Section */}
        <div className="mt-32 text-center">
          <h2 className="text-3xl font-bold mb-12">Trusted by Hindi Speakers Worldwide</h2>
          <div className="grid gap-8 md:grid-cols-3">
            <div>
              <div className="text-4xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
                600M+
              </div>
              <div className="text-gray-600 mt-2">Hindi Speakers</div>
            </div>
            <div>
              <div className="text-4xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
                80%+
              </div>
              <div className="text-gray-600 mt-2">Error Detection Rate</div>
            </div>
            <div>
              <div className="text-4xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
                &lt;2s
              </div>
              <div className="text-gray-600 mt-2">Response Time</div>
            </div>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="mt-32 border-t bg-white/80 backdrop-blur-sm">
        <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
          <p className="text-center text-gray-600">
            © 2024 GoHindi. Built with ❤️ for Hindi speakers worldwide.
          </p>
        </div>
      </footer>
    </div>
  );
}
