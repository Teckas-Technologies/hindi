'use client';

import { useEditor, EditorContent } from '@tiptap/react';
import StarterKit from '@tiptap/starter-kit';
import Placeholder from '@tiptap/extension-placeholder';
import { useEffect, useState } from 'react';
import { apiClient } from '@/lib/api';
import type { GrammarError } from '@/types';

interface TextEditorProps {
  onWordCountChange?: (count: number) => void;
}

export default function TextEditor({ onWordCountChange }: TextEditorProps) {
  const [errors, setErrors] = useState<GrammarError[]>([]);
  const [isChecking, setIsChecking] = useState(false);
  const [wordCount, setWordCount] = useState(0);

  const editor = useEditor({
    extensions: [
      StarterKit,
      Placeholder.configure({
        placeholder: 'यहाँ लिखना शुरू करें... (Start writing here...)',
      }),
    ],
    content: '<p></p>',
    editorProps: {
      attributes: {
        class: 'prose prose-lg max-w-none focus:outline-none min-h-[400px] p-8 text-lg',
        style: 'font-family: system-ui, sans-serif;',
      },
    },
    onUpdate: ({ editor }) => {
      const text = editor.getText();
      const count = text.trim().split(/\s+/).filter(Boolean).length;
      setWordCount(count);
      onWordCountChange?.(count);
    },
  });

  const checkGrammar = async () => {
    if (!editor) return;

    const text = editor.getText();
    if (!text.trim()) {
      setErrors([]);
      return;
    }

    setIsChecking(true);
    try {
      const response = await apiClient.check.grammar(text);
      if (response.success && response.data) {
        setErrors(response.data.errors || []);
      }
    } catch (error: any) {
      console.error('Grammar check error:', error);
      if (error.response?.status === 403) {
        alert('Monthly word limit exceeded. Please upgrade to Pro or Premium.');
      }
    } finally {
      setIsChecking(false);
    }
  };

  const highlightErrors = () => {
    if (!editor || errors.length === 0) return;

    // This is a simplified version. In production, you'd use a custom TipTap extension
    // to properly highlight errors with decorations
    console.log('Errors to highlight:', errors);
  };

  useEffect(() => {
    highlightErrors();
  }, [errors]);

  return (
    <div className="w-full">
      <div className="mb-4 flex items-center justify-between">
        <div className="text-sm text-gray-600">
          {wordCount} {wordCount === 1 ? 'word' : 'words'}
        </div>
        <button
          onClick={checkGrammar}
          disabled={isChecking}
          className="rounded-lg bg-gradient-to-r from-orange-600 to-green-600 px-6 py-2 text-white hover:opacity-90 disabled:opacity-50"
        >
          {isChecking ? 'Checking...' : 'Check Grammar'}
        </button>
      </div>

      <div className="rounded-lg border-2 border-gray-200 bg-white shadow-sm">
        <EditorContent editor={editor} />
      </div>

      {/* Error Panel */}
      {errors.length > 0 && (
        <div className="mt-4 rounded-lg border border-red-200 bg-red-50 p-4">
          <h3 className="mb-3 font-semibold text-red-900">
            Found {errors.length} {errors.length === 1 ? 'issue' : 'issues'}:
          </h3>
          <div className="space-y-2">
            {errors.map((error) => (
              <div
                key={error.id}
                className="rounded border border-red-300 bg-white p-3"
              >
                <div className="font-medium text-red-800">{error.message}</div>
                {error.explanation && (
                  <div className="mt-1 text-sm text-gray-600">
                    {error.explanation}
                  </div>
                )}
                {error.suggestions.length > 0 && (
                  <div className="mt-2">
                    <span className="text-sm font-medium">Suggestions: </span>
                    <div className="mt-1 flex flex-wrap gap-2">
                      {error.suggestions.map((suggestion, idx) => (
                        <button
                          key={idx}
                          className="rounded bg-green-100 px-3 py-1 text-sm text-green-800 hover:bg-green-200"
                          onClick={() => {
                            // In production, replace the error text with suggestion
                            console.log('Apply suggestion:', suggestion);
                          }}
                        >
                          {suggestion}
                        </button>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
