export interface MessagePreview {
  id: string;
  thread_id: string | null;
  sender: string;
  recipient: string | null;
  subject: string;
  preview: string | null;
  sent_at: string | null;
  received_at: string;
}

export interface MessageDetail {
  id: string;
  thread_id: string | null;
  sender: string;
  recipient: string | null;
  subject: string;
  text_body: string | null;
  html_body: string | null;
  sent_at: string | null;
  received_at: string;
}

export type Tab = "received" | "sent";
