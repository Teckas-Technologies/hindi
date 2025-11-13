'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { useAuthStore } from '@/lib/auth-store';
import TextEditor from '@/components/Editor/TextEditor';

export default function EditorPage() {
  const router = useRouter();
  const { isAuthenticated, user, logout, checkAuth } = useAuthStore();
  const [wordCount, setWordCount] = useState(0);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const init = async () => {
      await checkAuth();
      setIsLoading(false);
    };
    init();
  }, [checkAuth]);

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, isLoading, router]);

  if (isLoading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <div className="text-lg">Loading...</div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return null;
  }

  const limit = user?.subscriptionTier === 'free' ? 500 : null;
  const used = user?.wordsUsedThisMonth || 0;
  const remaining = limit ? limit - used : null;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="border-b bg-white shadow-sm">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex h-16 items-center justify-between">
            <Link href="/" className="text-2xl font-bold bg-gradient-to-r from-orange-600 to-green-600 bg-clip-text text-transparent">
              गोहिंदी GoHindi
            </Link>

            <div className="flex items-center gap-6">
              <div className="text-sm text-gray-600">
                {user?.subscriptionTier === 'free' ? (
                  <span>
                    {remaining} / {limit} words remaining this month
                  </span>
                ) : (
                  <span className="font-medium text-green-600">
                    Unlimited ✓
                  </span>
                )}
              </div>

              <div className="text-sm text-gray-700">
                {user?.email}
              </div>

              <button
                onClick={logout}
                className="text-sm text-gray-600 hover:text-gray-900"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Editor */}
      <main className="mx-auto max-w-5xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="mb-6">
          <h1 className="text-3xl font-bold text-gray-900">Hindi Editor</h1>
          <p className="mt-2 text-gray-600">
            Write in Hindi and get instant grammar and spelling suggestions
          </p>
        </div>

        {/* Upgrade Notice for Free Users */}
        {user?.subscriptionTier === 'free' && remaining !== null && remaining < 100 && (
          <div className="mb-6 rounded-lg border border-orange-200 bg-orange-50 p-4">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="font-medium text-orange-900">
                  Running low on words!
                </h3>
                <p className="mt-1 text-sm text-orange-700">
                  You have {remaining} words left this month.
                </p>
              </div>
              <Link
                href="/pricing"
                className="rounded-lg bg-orange-600 px-4 py-2 text-white hover:bg-orange-700"
              >
                Upgrade Now
              </Link>
            </div>
          </div>
        )}

        <TextEditor onWordCountChange={setWordCount} />
      </main>
    </div>
  );
}
