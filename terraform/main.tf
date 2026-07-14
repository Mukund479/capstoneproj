terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
  subscription_id = "d008c7cc-9795-4292-bf79-74ae52cda63d"
}

data "azurerm_resource_group" "rg" {
  name = "LabsKraft-AI"
}

resource "azurerm_storage_account" "storage" {
  name                     = "mjcapstone2601"
  resource_group_name      = data.azurerm_resource_group.rg.name
  location                 = data.azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
}

output "storage_account_name" {
  value = azurerm_storage_account.storage.name
}
