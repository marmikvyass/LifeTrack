
import {
  View,
  Text,
  Pressable,
  StyleSheet,
  Alert,
} from "react-native";

import { useAuth } from "@/context/auth_context";

export default function Index() {
  const { user, signOut } = useAuth();

  const handleLogout = async () => {
    try {
      await signOut();
    } catch {
      Alert.alert("Error", "Unable to log out. Please try again.");
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Welcome to LifeTrack!</Text>

      <Text style={styles.subtitle}>
        Hello, {user?.username}
      </Text>

      <Pressable
        style={styles.logoutButton}
        onPress={handleLogout}
      >
        <Text style={styles.logoutText}>Logout</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: "#F3F7FF",
    padding: 20,
  },
  title: {
    fontSize: 25,
    fontWeight: "bold",
    color: "#1765F5",
  },
  subtitle: {
    fontSize: 16,
    marginTop: 12,
    color: "#52688B",
  },
  logoutButton: {
    marginTop: 30,
    backgroundColor: "#E53935",
    paddingVertical: 14,
    paddingHorizontal: 45,
    borderRadius: 14,
  },
  logoutText: {
    color: "#FFFFFF",
    fontSize: 16,
    fontWeight: "700",
  },
});
