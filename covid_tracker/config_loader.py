import yaml
import os
import logging

class ConfigLoader:
    def __init__(self, config_path="config/config.yaml"):
        self.config_path = config_path
        self.config = self.load_config()

    def load_config(self):
        """Load YAML configuration file."""
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, "r") as f:
            try:
                config = yaml.safe_load(f)
            except yaml.YAMLError as e:
                raise Exception(f"Error parsing YAML file: {e}")

        return config

    def get(self, section, key=None, default=None):
        """Retrieve config section or a specific key within a section."""
        if section not in self.config:
            return default
        if key:
            return self.config[section].get(key, default)
        return self.config[section]

# Optional: Setup logging based on config
def setup_logging(config):
    log_folder = config.get("paths").get("logs_folder")
    log_file = config.get("paths").get("log_file")
    os.makedirs(log_folder, exist_ok=True)
    log_path = os.path.join(log_folder, log_file)

    log_level_str = config.get("logging").get("level").upper()
    log_level = getattr(logging, log_level_str, logging.INFO)

    log_format = config.get("logging").get("format")
    date_format = config.get("logging").get("date_format")

    logging.basicConfig(
        filename=log_path,
        level=log_level,
        format=log_format,
        datefmt=date_format
    )

    logging.info("Logging initialized.")

# Example usage
if __name__ == "__main__":
    config_loader = ConfigLoader()
    config = config_loader.config
    setup_logging(config)

    print("Top N countries to report:", config_loader.get("settings", "top_n_countries"))
    print("COVID API URL:", config_loader.get("api", "base_url"))
