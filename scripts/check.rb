require "yaml"
Dir.chdir(File.expand_path("..", __dir__))
dirs = Dir.glob("skills/*").select { |p| File.directory?(p) }
abort "No skills found" if dirs.empty?
dirs.each do |dir|
  name = File.basename(dir)
  match = File.read("#{dir}/SKILL.md").match(/\A---\r?\n(.*?)^---\r?\n(.+)\z/m)
  abort "#{dir}: missing frontmatter or instructions" unless match && !match[2].strip.empty?
  meta = YAML.safe_load(match[1])
  abort "#{dir}: invalid name" unless meta["name"] == name && name.size <= 64 && name.match?(/\A[a-z0-9]+(-[a-z0-9]+)*\z/)
  desc = meta["description"]
  abort "#{dir}: invalid description" unless desc.is_a?(String) && desc.strip.size.between?(1, 1024)
  puts "OK #{name}"
end
