import { createContext, useContext } from 'react';

/**
 * Everything a node needs from the app: the schema, the pattern, the guided-connection state
 * (active slot, compatible targets) and the callbacks. Adapted from ActiveHandleContext of
 * React_flow_test.
 */
export const TrainerContext = createContext(null);

export function useTrainer() {
  return useContext(TrainerContext);
}
