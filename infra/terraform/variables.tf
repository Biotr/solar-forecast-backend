variable "instance_type" {
  description = "EC2 instance's type."
  type        = string
  default     = "t3.micro"
}

variable "public_key_path" {
  description = "Public key for SSH to EC2 instance"
  type        = string
  default     = "/home/pkielbow/.ssh/instance_A/id_ed25519.pub"
}
