
import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';

interface PermissionsContextType {
  cameraEnabled: boolean;
  micEnabled: boolean;
  toggleCamera: () => Promise<void>;
  toggleMic: () => Promise<void>;
}

const PermissionsContext = createContext<PermissionsContextType | undefined>(undefined);

export const PermissionsProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [cameraEnabled, setCameraEnabled] = useState(false);
  const [micEnabled, setMicEnabled] = useState(false);

  // Sync with browser permission API state initially
  useEffect(() => {
    const checkPermissions = async () => {
      try {
        const cameraStatus = await navigator.permissions.query({ name: 'camera' as any });
        const micStatus = await navigator.permissions.query({ name: 'microphone' as any });
        
        setCameraEnabled(cameraStatus.state === 'granted');
        setMicEnabled(micStatus.state === 'granted');

        cameraStatus.onchange = () => setCameraEnabled(cameraStatus.state === 'granted');
        micStatus.onchange = () => setMicEnabled(micStatus.state === 'granted');
      } catch (e) {
        console.warn("Permissions API not fully supported");
      }
    };
    checkPermissions();
  }, []);

  const toggleCamera = async () => {
    if (cameraEnabled) {
      setCameraEnabled(false);
    } else {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        stream.getTracks().forEach(track => track.stop());
        setCameraEnabled(true);
      } catch (err) {
        setCameraEnabled(false);
      }
    }
  };

  const toggleMic = async () => {
    if (micEnabled) {
      setMicEnabled(false);
    } else {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        stream.getTracks().forEach(track => track.stop());
        setMicEnabled(true);
      } catch (err) {
        setMicEnabled(false);
      }
    }
  };

  return (
    <PermissionsContext.Provider value={{ cameraEnabled, micEnabled, toggleCamera, toggleMic }}>
      {children}
    </PermissionsContext.Provider>
  );
};

export const usePermissions = () => {
  const context = useContext(PermissionsContext);
  if (!context) throw new Error('usePermissions must be used within a PermissionsProvider');
  return context;
};
