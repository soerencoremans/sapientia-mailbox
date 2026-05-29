import { useEffect, useState } from "react";
import { fetchMailboxes } from "./api/mailboxes.ts";
import type { Mailbox } from "./types/mailbox.ts";
import type { Tab } from "./types/message.ts";
import MailboxSidebar from "./components/MailboxSidebar.tsx";
import MessageList from "./components/MessageList.tsx";
import MessageDetail from "./components/MessageDetail.tsx";

const TABS: { label: string; value: Tab }[] = [
  { label: "Received", value: "received" },
  { label: "Sent", value: "sent" },
];

export default function App() {
  const [mailboxes, setMailboxes] = useState<Mailbox[]>([]);
  const [mailboxesLoading, setMailboxesLoading] = useState(true);
  const [selectedMailbox, setSelectedMailbox] = useState<Mailbox | null>(null);
  const [tab, setTab] = useState<Tab>("received");
  const [openMessageId, setOpenMessageId] = useState<string | null>(null);

  useEffect(() => {
    fetchMailboxes()
      .then(setMailboxes)
      .finally(() => setMailboxesLoading(false));
  }, []);

  function handleSelectMailbox(mailbox: Mailbox) {
    setSelectedMailbox(mailbox);
    setTab("received");
    setOpenMessageId(null);
  }

  function handleTabChange(next: Tab) {
    setTab(next);
    setOpenMessageId(null);
  }

  return (
    <div className="flex h-screen bg-white overflow-hidden">
      <MailboxSidebar
        mailboxes={mailboxes}
        selected={selectedMailbox}
        onSelect={handleSelectMailbox}
        loading={mailboxesLoading}
      />

      <main className="flex-1 flex flex-col min-w-0">
        {selectedMailbox ? (
          <>
            <header className="flex items-center gap-0 px-5 pt-5 pb-0 border-b border-gray-100">
              <div className="mr-4">
                <p className="text-xs text-gray-400">{selectedMailbox.address}</p>
                {selectedMailbox.display_name && (
                  <p className="text-sm font-medium text-gray-700">{selectedMailbox.display_name}</p>
                )}
              </div>
              <div className="flex gap-0 ml-auto">
                {TABS.map((t) => (
                  <button
                    key={t.value}
                    onClick={() => handleTabChange(t.value)}
                    className={`px-4 py-2.5 text-sm font-medium border-b-2 transition-colors ${
                      tab === t.value
                        ? "border-gray-900 text-gray-900"
                        : "border-transparent text-gray-400 hover:text-gray-600"
                    }`}
                  >
                    {t.label}
                  </button>
                ))}
              </div>
            </header>

            <MessageList
              key={`${selectedMailbox.id}-${tab}`}
              mailbox={selectedMailbox}
              tab={tab}
              onSelectMessage={setOpenMessageId}
            />
          </>
        ) : (
          <div className="flex-1 flex items-center justify-center text-gray-300 text-sm">
            Select a mailbox
          </div>
        )}
      </main>

      {openMessageId && (
        <MessageDetail
          messageId={openMessageId}
          onClose={() => setOpenMessageId(null)}
        />
      )}
    </div>
  );
}
