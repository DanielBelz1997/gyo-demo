import type { Team } from "../teamsApi";
import { InviteForm } from "./InviteForm";

export function TeamList({ teams }: { teams: Team[] }) {
  return (
    <ul>
      {teams.map((team) => (
        <li key={team.id}>
          {team.name}
          <InviteForm teamId={team.id} />
        </li>
      ))}
    </ul>
  );
}
