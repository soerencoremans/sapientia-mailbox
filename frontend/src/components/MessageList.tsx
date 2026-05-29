import { useEffect, useState } from "react";
import { fetchMessages } from "../api/messages.ts";
import type { MessagePreview, Tab } from "../types/message.ts";
import type { Mailbox } from "../types/mailbox.ts";
import { relativeTime } from "../utils/time.ts";

interface Props {
  mailbox: Mailbox;
  tab: Tab;
  onSelectMessage: (id: string) => void;
}

export default function MessageList({ mailbox, tab, onSelectMessage }: Props) {
  const [messages, setMessages] = useState<MessagePreview[]>([]);
  const [nextCursor, setNextCursor] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [loadingMore, setLoadingMore] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setMessages([]);
    setNextCursor(null);
    setError(null);
    setLoading(true);

    const params =
      tab === "received"
        ? { recipient: mailbox.address }
        : { sender: mailbox.address };

    fetchMessages(params)
      .then((res) => {
        setMessages(res.messages);
        setNextCursor(res.next_cursor);
      })
      .catch(() => setError("Failed to load messages"))
      .finally(() => setLoading(false));
  }, [mailbox.id, tab]);

  function loadMore() {
    if (!nextCursor || loadingMore) return;
    setLoadingMore(true);

    const params =
      tab === "received"
        ? { recipient: mailbox.address, before_id: nextCursor }
        : { sender: mailbox.address, before_id: nextCursor };

    fetchMessages(params)
      .then((res) => {
        setMessages((prev) => [...prev, ...res.messages]);
        setNextCursor(res.next_cursor);
      })
      .catch(() => setError("Failed to load more messages"))
      .finally(() => setLoadingMore(false));
  }

  if (loading) {
    return <div className="flex-1 flex items-center justify-center text-gray-400 text-sm">Loading…</div>;
  }

  if (error) {
    return <div className="flex-1 flex items-center justify-center text-red-500 text-sm">{error}</div>;
  }

  if (messages.length === 0) {
    return <div className="flex-1 flex items-center justify-center text-gray-400 text-sm">No messages</div>;
  }

  return (
    <div className="flex-1 overflow-y-auto">
      <ul className="divide-y divide-gray-100">
        {messages.map((msg) => {
          const counterpart = tab === "received" ? msg.sender : msg.recipient ?? "—";
          const timestamp = msg.sent_at ?? msg.received_at;
          return (
            <li key={msg.id}>
              <button
                onClick={() => onSelectMessage(msg.id)}
                className="w-full text-left px-5 py-4 hover:bg-gray-50 transition-colors"
              >
                <div className="flex items-baseline justify-between gap-2 mb-1">
                  <span className="text-sm font-medium text-gray-900 truncate">{counterpart}</span>
                  <span className="text-xs text-gray-400 shrink-0">{relativeTime(timestamp)}</span>
                </div>
                <div className="text-sm text-gray-700 truncate mb-0.5">{msg.subject}</div>
                {msg.preview && (
                  <div className="text-xs text-gray-400 truncate">{msg.preview}</div>
                )}
              </button>
            </li>
          );
        })}
      </ul>
      {nextCursor && (
        <div className="p-4 flex justify-center">
          <button
            onClick={loadMore}
            disabled={loadingMore}
            className="text-sm text-gray-500 hover:text-gray-700 disabled:opacity-50"
          >
            {loadingMore ? "Loading…" : "Load more"}
          </button>
        </div>
      )}
    </div>
  );
}
