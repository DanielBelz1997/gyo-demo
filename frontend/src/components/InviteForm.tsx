import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { inviteMember } from "../teamsApi";

export function InviteForm({ teamId }: { teamId: number }) {
  const [email, setEmail] = useState("");
  const invite = useMutation({ mutationFn: () => inviteMember(teamId, email, "admin") });

  return (
    <form onSubmit={(event) => { event.preventDefault(); invite.mutate(); }}>
      <input value={email} onChange={(event) => setEmail(event.target.value)} />
      <button type="submit">Invite</button>
    </form>
  );
}
