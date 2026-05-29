import type { Mailbox } from "../types/mailbox.ts";
import client from "./client.ts";

export async function fetchMailboxes(): Promise<Mailbox[]> {
  const res = await client.get<Mailbox[]>("/mailboxes");
  return res.data;
}
