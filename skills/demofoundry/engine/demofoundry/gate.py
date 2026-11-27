"""Move an episode through its stages. Review mode stops at each checkpoint.

  demofoundry episode <episode> stage <stage>
  demofoundry episode <episode> approve <checkpoint>
  demofoundry episode <episode> fail "<reason>"

Stages: script, kit, voice, visuals, review, publish.
Checkpoints: script, voice, look, acceptance. Only the user approves one.
A script whose SCRIPT.md still has <placeholders> cannot be approved or left.
Publishing always needs acceptance, in both modes.
Auto shows no preview until ``demofoundry audit`` passes on the generated files.
"""
import sys

from . import audit, episode, io, plan

GATES = {'kit': 'script', 'visuals': 'voice', 'review': 'look', 'publish': 'acceptance'}
ALWAYS = {'acceptance'}


def blocked(state, stage):
    """The checkpoints that stop an episode from entering ``stage``."""
    target = episode.STAGES.index(stage)
    out = []
    for name, cp in GATES.items():
        if episode.STAGES.index(name) > target:
            continue
        if state['mode'] == 'auto' and cp not in ALWAYS:
            continue
        if state['checkpoints'].get(cp) == 'pending':
            out.append(cp)
    return out


def audit_problem(ep, state):
    """Why an auto episode may not enter review yet."""
    if state['mode'] != 'auto':
        return None
    result = state.get('audit')
    if not result:
        return 'no audit yet: run demofoundry audit'
    if result['digest'] != audit.digest(ep):
        return 'generated files changed since the audit: run demofoundry audit again'
    return None if result['passed'] else f'audit failed: {result["summary"]}'


def content_problem(ep, checkpoint):
    """What in the episode's own documents stops this checkpoint, if anything."""
    if checkpoint == 'script':
        missing = plan.gaps(ep)
        return f'SCRIPT.md still has placeholders: {", ".join(missing)}' if missing else None
    return None


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3 or argv[1] not in ('stage', 'approve', 'fail'):
        sys.exit(__doc__)
    ep, action, value = argv
    state = episode.load_state(ep)
    if action == 'stage':
        if value not in episode.STAGES:
            sys.exit(f'✗ unknown stage {value!r}; use {", ".join(episode.STAGES)}')
        waiting = blocked(state, value)
        if waiting:
            sys.exit(f'✗ waiting for user approval: {", ".join(waiting)}')
        here, there = episode.STAGES.index(state['stage']), episode.STAGES.index(value)
        crossed = [s for s in episode.STAGES[here:there] if s == 'script']
        problem = audit_problem(ep, state) if value == 'review' else None
        for s in crossed:
            problem = problem or content_problem(ep, s)
        if problem:
            sys.exit(f'✗ {problem}')
        state.update(stage=value, failure=None)
    elif action == 'approve':
        if value not in state['checkpoints']:
            sys.exit(f'✗ unknown checkpoint {value!r}')
        problem = content_problem(ep, value)
        if problem:
            sys.exit(f'✗ {problem}')
        state['checkpoints'][value] = 'approved'
    else:
        state['failure'] = value
    io.write_json(ep, 'episode.json', state)
    print(f'✓ {state["stage"]}: {state["checkpoints"]}' + (f' ✗ {state["failure"]}' if state['failure'] else ''))


if __name__ == '__main__':
    main()
