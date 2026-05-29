import type { MessageDetail, MessagePreview } from "../types/message.ts";
import client from "./client.ts";

interface ListMessagesParams {
  sender?: string;
  recipient?: string;
  before_id?: string;
  limit?: number;
}

interface ListMessagesResponse {
  messages: MessagePreview[];
  next_cursor: string | null;
}

export async function fetchMessages(params: ListMessagesParams): Promise<ListMessagesResponse> {
  const res = await client.get<ListMessagesResponse>("/messages", { params });
  return res.data;
}

export async function fetchMessage(id: string): Promise<MessageDetail> {
  const res = await client.get<MessageDetail>(`/messages/${id}`);
  return res.data;
}
