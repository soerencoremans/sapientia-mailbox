import type { Mailbox } from "../types/mailbox.ts";

interface Props {
  mailboxes: Mailbox[];
  selected: Mailbox | null;
  onSelect: (mailbox: Mailbox) => void;
  loading: boolean;
}

export default function MailboxSidebar({ mailboxes, selected, onSelect, loading }: Props) {
  return (
    <aside className="w-64 shrink-0 bg-gray-900 text-white flex flex-col h-full">
      <div className="px-4 py-5 border-b border-gray-700">
        <h1 className="text-lg font-semibold tracking-tight">Sapientia Mail</h1>
      </div>
      <nav className="flex-1 overflow-y-auto py-2">
        {loading && (
          <p className="px-4 py-3 text-sm text-gray-400">Loading…</p>
        )}
        {!loading && mailboxes.length === 0 && (
          <p className="px-4 py-3 text-sm text-gray-400">No mailboxes</p>
        )}
        {mailboxes.map((mb) => {
          const active = selected?.id === mb.id;
          return (
            <button
              key={mb.id}
              onClick={() => onSelect(mb)}
              className={`w-full text-left px-4 py-3 text-sm transition-colors ${
                active
                  ? "bg-gray-700 text-white"
                  : "text-gray-300 hover:bg-gray-800 hover:text-white"
              }`}
            >
              <div className="font-medium truncate">{mb.display_name ?? mb.address}</div>
              {mb.display_name && (
                <div className="text-xs text-gray-400 truncate mt-0.5">{mb.address}</div>
              )}
            </button>
          );
        })}
      </nav>
    </aside>
  );
}
