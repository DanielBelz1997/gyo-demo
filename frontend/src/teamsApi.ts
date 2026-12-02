export interface Team {
  id: number;
  name: string;
}

const headers = { Authorization: "Bearer demo-token", "Content-Type": "application/json" };

export async function fetchTeams(): Promise<Team[]> {
  const response = await fetch("/api/teams", { headers });

  return response.json();
}

export async function inviteMember(teamId: number, email: string, role: string): Promise<void> {
  await fetch(`/api/teams/${teamId}/invites`, { method: "POST", headers, body: JSON.stringify({ email, role }) });
}
