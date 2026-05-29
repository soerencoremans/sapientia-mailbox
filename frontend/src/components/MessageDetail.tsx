import { useEffect, useState } from "react";
import { fetchMessage } from "../api/messages.ts";
import type { MessageDetail as MessageDetailType } from "../types/message.ts";

interface Props {
  messageId: string;
  onClose: () => void;
}

export default function MessageDetail({ messageId, onClose }: Props) {
  const [message, setMessage] = useState<MessageDetailType | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    setError(null);
    setMessage(null);
    fetchMessage(messageId)
      .then(setMessage)
      .catch(() => setError("Failed to load message"))
      .finally(() => setLoading(false));
  }, [messageId]);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div className="absolute inset-0 bg-black/40" onClick={onClose} />
      <div className="relative bg-white rounded-xl shadow-2xl w-full max-w-2xl max-h-[85vh] flex flex-col">
        <div className="flex items-center justify-between px-6 py-4 border-b border-gray-100">
          <h2 className="text-base font-semibold text-gray-900 truncate pr-4">
            {loading ? "Loading…" : (message?.subject ?? "Message")}
          </h2>
          <button
            onClick={onClose}
            className="shrink-0 text-gray-400 hover:text-gray-600 transition-colors text-xl leading-none"
          >
            ×
          </button>
        </div>

        <div className="overflow-y-auto flex-1 px-6 py-4">
          {loading && <p className="text-sm text-gray-400">Loading…</p>}
          {error && <p className="text-sm text-red-500">{error}</p>}
          {message && (
            <>
              <dl className="text-sm mb-4 space-y-1">
                <div className="flex gap-2">
                  <dt className="text-gray-400 w-16 shrink-0">From</dt>
                  <dd className="text-gray-800">{message.sender}</dd>
                </div>
                <div className="flex gap-2">
                  <dt className="text-gray-400 w-16 shrink-0">To</dt>
                  <dd className="text-gray-800">{message.recipient ?? "—"}</dd>
                </div>
                <div className="flex gap-2">
                  <dt className="text-gray-400 w-16 shrink-0">Date</dt>
                  <dd className="text-gray-800">
                    {new Date(message.sent_at ?? message.received_at).toLocaleString()}
                  </dd>
                </div>
              </dl>
              <hr className="border-gray-100 mb-4" />
              {message.html_body ? (
                <iframe
                  srcDoc={message.html_body}
                  sandbox="allow-same-origin"
                  className="w-full min-h-64 border-0"
                  title="Message body"
                />
              ) : (
                <pre className="text-sm text-gray-700 whitespace-pre-wrap font-sans">
                  {message.text_body ?? "(no content)"}
                </pre>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
}
