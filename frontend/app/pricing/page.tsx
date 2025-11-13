import Link from 'next/link';

export default function PricingPage() {
  const plans = [
    {
      name: 'Free',
      price: '₹0',
      period: 'forever',
      features: [
        '500 words per month',
        'Basic grammar checking',
        'Spelling correction',
        'Hinglish to Hindi',
        'Educational tooltips',
      ],
      cta: 'Get Started',
      href: '/signup',
      highlighted: false,
    },
    {
      name: 'Pro',
      price: '₹99',
      period: 'per month',
      features: [
        'Unlimited words',
        'Advanced grammar checking',
        'All features included',
        'Priority support',
        'No ads',
        'Save documents',
      ],
      cta: 'Upgrade to Pro',
      href: '/signup',
      highlighted: true,
    },
    {
      name: 'Premium',
      price: '₹199',
      period: 'per month',
      features: [
        'Everything in Pro',
        'API access',
        'Team features (up to 5 users)',
        'Custom dictionary',
        'Advanced analytics',
        'Dedicated support',
      ],
      cta: 'Upgrade to Premium',
      href: '/signup',
      highlighted: false,
    },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-white to-green-50">
      {/* Navigation */}
      <nav className="border-b bg-white/80 backdrop-blur-sm">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex h-16 items-center justify-between">
            <Link href="/" className="text-2xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
              गोहिंदी GoHindi
            </Link>
            <div className="flex items-center gap-4">
              <Link href="/login" className="text-gray-700 hover:text-gray-900">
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

      {/* Pricing Section */}
      <main className="mx-auto max-w-7xl px-4 py-20 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900">
            Simple, Transparent Pricing
          </h1>
          <p className="mt-4 text-xl text-gray-600">
            Choose the plan that works best for you
          </p>
        </div>

        <div className="grid gap-8 lg:grid-cols-3">
          {plans.map((plan) => (
            <div
              key={plan.name}
              className={`rounded-2xl p-8 ${
                plan.highlighted
                  ? 'bg-gradient-to-br from-orange-600 to-green-600 text-white shadow-2xl scale-105'
                  : 'bg-white shadow-lg'
              }`}
            >
              <h3 className={`text-2xl font-bold ${plan.highlighted ? 'text-white' : 'text-gray-900'}`}>
                {plan.name}
              </h3>
              <div className="mt-4 flex items-baseline">
                <span className={`text-5xl font-bold ${plan.highlighted ? 'text-white' : 'text-gray-900'}`}>
                  {plan.price}
                </span>
                <span className={`ml-2 ${plan.highlighted ? 'text-white/80' : 'text-gray-600'}`}>
                  {plan.period}
                </span>
              </div>

              <ul className="mt-8 space-y-4">
                {plan.features.map((feature) => (
                  <li key={feature} className="flex items-start">
                    <span className={`mr-3 ${plan.highlighted ? 'text-white' : 'text-green-600'}`}>
                      ✓
                    </span>
                    <span className={plan.highlighted ? 'text-white' : 'text-gray-600'}>
                      {feature}
                    </span>
                  </li>
                ))}
              </ul>

              <Link
                href={plan.href}
                className={`mt-8 block w-full rounded-lg py-3 text-center font-semibold transition-colors ${
                  plan.highlighted
                    ? 'bg-white text-orange-600 hover:bg-gray-100'
                    : 'bg-gradient-to-r from-orange-600 to-green-600 text-white hover:opacity-90'
                }`}
              >
                {plan.cta}
              </Link>
            </div>
          ))}
        </div>

        {/* FAQ Section */}
        <div className="mt-32">
          <h2 className="text-3xl font-bold text-center mb-12">
            Frequently Asked Questions
          </h2>
          <div className="max-w-3xl mx-auto space-y-6">
            <div className="bg-white rounded-lg p-6 shadow">
              <h3 className="font-semibold text-lg mb-2">
                What counts as a word?
              </h3>
              <p className="text-gray-600">
                We count each Hindi or English word separated by spaces. Punctuation is not counted.
              </p>
            </div>
            <div className="bg-white rounded-lg p-6 shadow">
              <h3 className="font-semibold text-lg mb-2">
                Can I upgrade or downgrade anytime?
              </h3>
              <p className="text-gray-600">
                Yes! You can change your plan at any time. Upgrades are immediate, and downgrades take effect at the end of your billing period.
              </p>
            </div>
            <div className="bg-white rounded-lg p-6 shadow">
              <h3 className="font-semibold text-lg mb-2">
                Is there a student discount?
              </h3>
              <p className="text-gray-600">
                Yes! We offer 50% off Pro plan for students with a valid .edu email or student ID. Contact support for details.
              </p>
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
